import os
import uuid
from typing import List, Dict, Any, Tuple, Optional
try:
    from qdrant_client import QdrantClient
    from qdrant_client.models import (
        VectorParams, Distance, PointStruct, 
        SparseVectorParams, SparseVector,
        Filter, FieldCondition, MatchValue
    )
except ImportError:
    raise ImportError("Please install qdrant-client: pip install qdrant-client")

from core.schemas import ChunkMetadata, RetrievedChunk

class QdrantStore:
    """
    Interface to Qdrant (local disk path, Docker container, or Qdrant Cloud).
    Handles storage and retrieval of Dense and Sparse vectors.
    """
    def __init__(
        self,
        host: str = "localhost",
        port: int = 6333,
        url: Optional[str] = None,
        api_key: Optional[str] = None,
        path: Optional[str] = None,
        collection_name: str = "3gpp_standards"
    ):
        target_path = path or os.environ.get("QDRANT_PATH")
        target_url = url or os.environ.get("QDRANT_URL")
        target_api_key = api_key or os.environ.get("QDRANT_API_KEY")
        if target_path:
            self.client = QdrantClient(path=target_path)
        elif target_url:
            self.client = QdrantClient(url=target_url, api_key=target_api_key)
        else:
            self.client = QdrantClient(host=host, port=port)
        self.collection_name = collection_name
        self._ensure_collection_exists()

    def close(self) -> None:
        """Closes the underlying Qdrant client cleanly (prevents shutdown warnings in local mode)."""
        if getattr(self, "client", None) is not None:
            self.client.close()

    def _ensure_collection_exists(self):
        """Creates the collection with both Dense and Sparse vector support if it doesn't exist."""
        if not self.client.collection_exists(self.collection_name):
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config={
                    "dense": VectorParams(size=1024, distance=Distance.COSINE)
                },
                sparse_vectors_config={
                    "sparse": SparseVectorParams()
                }
            )

    def insert_chunks(
        self,
        chunks: List[Dict[str, Any]],
        dense_vecs: List[List[float]],
        sparse_vecs: List[Dict[str, float]],
        batch_size: int = 128,
    ):
        """
        Inserts chunks into Qdrant in batches to avoid oversized payloads/timeouts.
        `chunks` is the list of dicts returned by ClauseAwareChunker.
        """
        points = []
        for i, chunk in enumerate(chunks):
            indices = [int(k) for k in sparse_vecs[i].keys()]
            values = list(sparse_vecs[i].values())

            point = PointStruct(
                id=chunk["metadata"].chunk_id,
                payload={
                    "text": chunk["text"],
                    **chunk["metadata"].model_dump()
                },
                vector={
                    "dense": dense_vecs[i],
                    "sparse": SparseVector(indices=indices, values=values)
                }
            )
            points.append(point)

        for start in range(0, len(points), batch_size):
            self.client.upsert(
                collection_name=self.collection_name,
                points=points[start:start + batch_size],
            )

    def search_dense(self, dense_vec: List[float], limit: int = 15, ts_filters: List[str] = None) -> List[RetrievedChunk]:
        """Searches using only the dense semantic vector."""
        query_filter = self._build_filter(ts_filters)
        
        response = self.client.query_points(
            collection_name=self.collection_name,
            query=dense_vec,
            using="dense",
            query_filter=query_filter,
            limit=limit,
            with_payload=True
        )
        return self._parse_results(response.points)

    def search_sparse(self, sparse_vec: Dict[str, float], limit: int = 15, ts_filters: List[str] = None) -> List[RetrievedChunk]:
        """Searches using only the sparse lexical vector (BM25 equivalent)."""
        query_filter = self._build_filter(ts_filters)
        
        indices = []
        values = []
        import zlib
        for k, v in sparse_vec.items():
            try:
                indices.append(int(k))
            except (ValueError, TypeError):
                indices.append(zlib.crc32(str(k).encode('utf-8')) % 250000)
            values.append(float(v))
        
        response = self.client.query_points(
            collection_name=self.collection_name,
            query=SparseVector(indices=indices, values=values),
            using="sparse",
            query_filter=query_filter,
            limit=limit,
            with_payload=True
        )
        return self._parse_results(response.points)

    def _build_filter(self, ts_filters: List[str] = None) -> Filter | None:
        """Helper to build Qdrant metadata filters."""
        if not ts_filters:
            return None
            
        # Example: if query detected we only want "38.331", filter by it
        conditions = []
        for ts in ts_filters:
            conditions.append(
                FieldCondition(key="ts_number", match=MatchValue(value=ts))
            )
            
        return Filter(should=conditions)

    def _parse_results(self, raw_results) -> List[RetrievedChunk]:
        """Converts Qdrant payload back into our strict Pydantic schemas."""
        parsed = []
        for res in raw_results:
            payload = dict(res.payload)
            text = payload.pop("text")
            
            # The rest of the payload should match ChunkMetadata
            metadata = ChunkMetadata(**payload)
            
            parsed.append(RetrievedChunk(
                text=text,
                metadata=metadata,
                score=res.score
            ))
        return parsed

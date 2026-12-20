import hashlib
import re
import uuid
from typing import List, Dict, Any, Callable, Optional
from pydantic import BaseModel

from core.schemas import ChunkMetadata, SourceType

# Deterministic UUID namespace so re-chunking produces identical chunk IDs across runs.
CHUNK_ID_NAMESPACE = uuid.UUID("a4b8f1d2-6e3c-4f9a-8c21-7d5e9f0b1a23")


class RawClause(BaseModel):
    """Temporary model used during parsing before final ChunkMetadata is built."""
    clause_id: str
    title: str
    content: str
    token_count: int = 0
    breadcrumb: str = ""
    parent_clause_id: str | None = None
    part_index: int = 0

class ClauseAwareChunker:
    """
    Custom chunker designed strictly for 3GPP hierarchical documents.
    It respects the logical boundaries (e.g., 5.3.1.2) rather than splitting
    blindly at fixed character counts.
    """
    def __init__(
        self, 
        max_tokens: int = 400, 
        min_tokens: int = 30, 
        token_counter: Callable[[str], int] = None
    ):
        self.max_tokens = max_tokens
        self.min_tokens = min_tokens
        
        # If no strict tokenizer is provided, use a simple heuristic (1 token ~= 4 chars)
        self.count_tokens = token_counter if token_counter else lambda text: len(text) // 4

    def chunk_document(self, text: str, ts_number: str, series: str, release_version: str) -> List[Dict[str, Any]]:
        """
        Main entry point. Takes raw text of a 3GPP document and returns final chunks.
        Returns a list of dictionaries containing 'text' and 'metadata' (matching ChunkMetadata).
        """
        # 1. Parse into raw clauses
        raw_clauses = self._extract_clauses(text)
        
        # 2. Build hierarchical breadcrumbs
        raw_clauses = self._build_breadcrumbs(raw_clauses)
        
        # 3. Merge undersized clauses (signal-to-noise ratio)
        raw_clauses = self._merge_undersized(raw_clauses)
        
        # 4. Split oversized clauses (context window budget)
        final_clauses = self._split_oversized(raw_clauses)
        
        # 5. Format into final Output
        return self._format_output(final_clauses, ts_number, series, release_version)

    def _extract_clauses(self, text: str) -> List[RawClause]:
        """
        Regex parser finding 3GPP headings like "5.3.1.2 Conditions".
        Matches a line starting with numbers separated by dots, followed by a space and text.
        """
        # Regex breakdown: 
        # ^(\d+(?:\.\d+)*) -> Captures the clause number (e.g., 5, 5.3, 5.3.1.2) at the start of a line
        # \s+([^\n]+) -> Captures the title (everything else on the line)
        heading_pattern = re.compile(r"^(\d+(?:\.\d+)*)\s+([^\n]+)", re.MULTILINE)
        
        matches = list(heading_pattern.finditer(text))
        clauses = []
        
        for i, match in enumerate(matches):
            clause_id = match.group(1).strip()
            title = match.group(2).strip()
            
            # The content is everything from the end of this heading to the start of the next
            start_idx = match.end()
            end_idx = matches[i+1].start() if i + 1 < len(matches) else len(text)
            
            content = text[start_idx:end_idx].strip()
            
            clauses.append(RawClause(
                clause_id=clause_id,
                title=title,
                content=content,
                token_count=self.count_tokens(content)
            ))
            
        return clauses

    def _build_breadcrumbs(self, clauses: List[RawClause]) -> List[RawClause]:
        """
        Derives the hierarchical path and parent ID for every clause.
        Example breadcrumb: "5.3 Mobility Management > 5.3.1 Handover > 5.3.1.2 Conditions"
        """
        # Dictionary to keep track of the most recent title for any given clause depth
        # e.g., "5.3": "Mobility Management"
        history = {}
        
        for clause in clauses:
            history[clause.clause_id] = clause.title
            
            parts = clause.clause_id.split('.')
            breadcrumb_parts = []
            
            # Reconstruct the path from the root down to the current clause
            for i in range(1, len(parts) + 1):
                ancestor_id = ".".join(parts[:i])
                ancestor_title = history.get(ancestor_id, "")
                if ancestor_title:
                    breadcrumb_parts.append(f"{ancestor_id} {ancestor_title}")
                    
            clause.breadcrumb = " > ".join(breadcrumb_parts)
            
            # Assign parent ID (if it's 5.3.1, parent is 5.3)
            if len(parts) > 1:
                clause.parent_clause_id = ".".join(parts[:-1])
                
        return clauses

    def _merge_undersized(self, clauses: List[RawClause]) -> List[RawClause]:
        """
        Merges clauses that have too few tokens (e.g. empty parent headers) into the next clause.
        """
        merged = []

        for i, current in enumerate(clauses):
            # If undersized and not the last element, merge it forward
            if current.token_count < self.min_tokens and i + 1 < len(clauses):
                next_clause = clauses[i + 1]
                combined_content = f"[{current.clause_id} {current.title}]\n{current.content}\n\n{next_clause.content}"
                next_clause.content = combined_content.strip()
                next_clause.token_count = self.count_tokens(next_clause.content)
            else:
                merged.append(current)

        return merged

    def _split_text_recursive(self, text: str, max_tokens: int, separators: Optional[List[str]] = None) -> List[str]:
        """
        Recursively splits text so every returned piece is at most max_tokens (according to self.count_tokens).
        Separator hierarchy: blank lines -> single newlines -> sentence boundaries -> whitespace -> characters.
        """
        text = text.strip()
        if not text:
            return []
        if self.count_tokens(text) <= max_tokens:
            return [text]

        if separators is None:
            separators = ["\n\n", "\n", "sentence", "word"]

        if not separators:
            # Hard character-window fallback for unbroken strings (e.g. long ASN.1 blobs)
            max_chars = max(1, max_tokens * 4)
            pieces = [text[i:i + max_chars].strip() for i in range(0, len(text), max_chars)]
            return [p for p in pieces if p]

        sep = separators[0]
        rest = separators[1:]

        if sep == "sentence":
            raw_units = re.split(r"(?<=[.!?])\s+", text)
            joiner = " "
        elif sep == "word":
            raw_units = text.split()
            joiner = " "
        else:
            raw_units = text.split(sep)
            joiner = sep

        units = [u.strip() for u in raw_units if u.strip()]

        # If this separator did not actually split the text, move directly to the next separator
        if len(units) <= 1:
            return self._split_text_recursive(text, max_tokens, rest)

        # Ensure every individual unit fits within max_tokens by recursing on oversized units
        normalized_units: List[str] = []
        for unit in units:
            if self.count_tokens(unit) > max_tokens:
                normalized_units.extend(self._split_text_recursive(unit, max_tokens, rest))
            else:
                normalized_units.append(unit)

        # Greedily pack units without exceeding max_tokens
        packed: List[str] = []
        current = ""
        for unit in normalized_units:
            candidate = f"{current}{joiner}{unit}" if current else unit
            if self.count_tokens(candidate) <= max_tokens:
                current = candidate
            else:
                if current:
                    packed.append(current)
                current = unit
        if current:
            packed.append(current)

        return packed

    def _split_oversized(self, clauses: List[RawClause]) -> List[RawClause]:
        """
        Splits clauses that exceed the token budget into smaller chunks.
        Every sub-chunk retains the original clause metadata, breadcrumb, and sequential part_index.
        """
        final_chunks = []

        for clause in clauses:
            if clause.token_count <= self.max_tokens:
                clause.part_index = 0
                final_chunks.append(clause)
                continue

            pieces = self._split_text_recursive(clause.content, self.max_tokens)
            for idx, piece in enumerate(pieces):
                sub_clause = clause.model_copy()
                sub_clause.content = piece
                sub_clause.token_count = self.count_tokens(piece)
                sub_clause.part_index = idx
                final_chunks.append(sub_clause)

        return final_chunks

    def _make_chunk_id(self, ts_number: str, release_version: str, clause_id: str, part_index: int, content: str) -> str:
        """Generates a deterministic UUIDv5 chunk identifier for reproducible re-indexing."""
        content_hash = hashlib.sha256(content.encode("utf-8")).hexdigest()[:16]
        key = f"3gpp:{ts_number}:{release_version}:{clause_id}:{part_index}:{content_hash}"
        return str(uuid.uuid5(CHUNK_ID_NAMESPACE, key))

    def _format_output(
        self,
        clauses: List[RawClause],
        ts_number: str,
        series: str,
        release_version: str
    ) -> List[Dict[str, Any]]:
        """
        Converts internal RawClauses into the final text + ChunkMetadata schema required by the pipeline.
        Prepends the breadcrumb to the text before embedding.
        """
        results = []
        for clause in clauses:
            embedded_text = f"CONTEXT PATH: {clause.breadcrumb}\n---\n{clause.content}"
            metadata = ChunkMetadata(
                chunk_id=self._make_chunk_id(
                    ts_number=ts_number,
                    release_version=release_version,
                    clause_id=clause.clause_id,
                    part_index=clause.part_index,
                    content=clause.content,
                ),
                ts_number=ts_number,
                series=series,
                release_version=release_version,
                clause_id=clause.clause_id,
                clause_title=clause.title,
                breadcrumb=clause.breadcrumb,
                parent_clause_id=clause.parent_clause_id,
                token_count=clause.token_count,
                source_type=SourceType.CORPUS
            )

            results.append({
                "text": embedded_text,
                "metadata": metadata
            })

        return results

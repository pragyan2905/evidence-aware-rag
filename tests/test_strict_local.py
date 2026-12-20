import os
import sys
from unittest.mock import patch

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), "existing_application"))

from services.embed_bge import BGEEmbedder
from services.rerank_bge import BGEReranker


def test_embedder_rejects_remote_in_strict_mode():
    with pytest.raises(RuntimeError, match="strict_local=True"):
        BGEEmbedder(use_remote=True, strict_local=True)


def test_reranker_rejects_remote_in_strict_mode():
    with pytest.raises(RuntimeError, match="strict_local=True"):
        BGEReranker(use_remote=True, strict_local=True)


def test_embedder_fails_loudly_when_local_model_missing():
    with patch.dict(sys.modules, {"FlagEmbedding": None}):
        with pytest.raises(RuntimeError, match="failed to load"):
            BGEEmbedder(use_remote=False, strict_local=True)


def test_reranker_fails_loudly_when_local_model_missing():
    with patch.dict(sys.modules, {"FlagEmbedding": None}):
        with pytest.raises(RuntimeError, match="failed to load"):
            BGEReranker(use_remote=False, strict_local=True)

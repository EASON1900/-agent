import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from rag.vector_store import VectorStore


class TestRagService:
    def test_vector_store_init(self):
        vs = VectorStore()
        assert vs.vector_store is not None
        assert vs.spliter is not None

    def test_get_retriever(self):
        vs = VectorStore()
        retriever = vs.get_retriever()
        assert retriever is not None

    def test_retrieve_docs(self):
        from rag.rag_service import RagSummarizeService
        rag = RagSummarizeService()
        docs = rag.retriever_docs("扫地机器人")
        assert isinstance(docs, list)
        if docs:
            assert hasattr(docs[0], "page_content")

    def test_rag_summarize(self):
        from rag.rag_service import RagSummarizeService
        rag = RagSummarizeService()
        result = rag.rag_summarize("大户型适合什么扫地机器人")
        assert isinstance(result, str)
        assert len(result) > 0

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from utils.config_handler import rag_conf, chroma_conf, prompts_conf, agent_conf


class TestConfigLoading:
    def test_rag_config(self):
        assert "chat_model_name" in rag_conf
        assert "embedding_model_name" in rag_conf

    def test_chroma_config(self):
        assert "collection_name" in chroma_conf
        assert "persist_directory" in chroma_conf
        assert "k" in chroma_conf
        assert "chunk_size" in chroma_conf

    def test_prompts_config(self):
        assert "main_prompt_path" in prompts_conf
        assert "rag_summarize_prompt_path" in prompts_conf
        assert "report_prompt_path" in prompts_conf

    def test_agent_config(self):
        assert "external_data_path" in agent_conf

    def test_config_files_exist(self):
        from utils.prompts_loader import load_system_prompts, load_rag_prompts, load_report_prompts

        main_prompt = load_system_prompts()
        assert len(main_prompt) > 0

        rag_prompt = load_rag_prompts()
        assert len(rag_prompt) > 0

        report_prompt = load_report_prompts()
        assert len(report_prompt) > 0

import os
import re
import yaml
from utils.path_tool import get_abs_path

def _resolve_env(raw: str) -> str:
    for var in re.findall(r'\$\{(\w+)\}', raw):
        raw = raw.replace(f'${{{var}}}', os.getenv(var, ''))
    return raw

def log_rag_config(config_path:str=get_abs_path("config/rag.yml"),encoding:str="utf-8"):
    with open(config_path,"r",encoding=encoding) as f:
        return yaml.load(f,Loader=yaml.FullLoader)

def log_chroma_config(config_path:str=get_abs_path("config/chroma.yml"),encoding:str="utf-8"):
    with open(config_path,"r",encoding=encoding) as f:
        return yaml.load(f,Loader=yaml.FullLoader)

def log_prompts_config(config_path:str=get_abs_path("config/prompts.yml"),encoding:str="utf-8"):
    with open(config_path,"r",encoding=encoding) as f:
        return yaml.load(f,Loader=yaml.FullLoader)

def log_agent_config(config_path:str=get_abs_path("config/agent.yml"),encoding:str="utf-8"):
    with open(config_path,"r",encoding=encoding) as f:
        raw = _resolve_env(f.read())
        return yaml.load(raw, Loader=yaml.FullLoader)

rag_conf=log_rag_config()
chroma_conf=log_chroma_config()
prompts_conf=log_prompts_config()
agent_conf=log_agent_config()


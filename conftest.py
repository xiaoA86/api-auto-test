from pathlib import Path
import pytest
import requests
import yaml
from logger import get_logger

logger = get_logger()
CONFIG_PATH = Path(__file__).parent / "config.yaml"

with open(CONFIG_PATH, "r", encoding="utf-8") as f:
    CONFIG = yaml.safe_load(f)


@pytest.fixture(scope="session")
def base_url():
    return CONFIG["base_url"]


@pytest.fixture(scope="session")
def timeout():
    return CONFIG["timeout"]


@pytest.fixture(scope="session")
def api_client(base_url):
    logger.info(f"初始化请求会话，base_url={base_url}")
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json"})
    yield session
    session.close()
import os
from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"
if ENV_PATH.exists():
    load_dotenv(ENV_PATH)


# Data Base
DB_CONNECTION_STRING = os.getenv("DB_CONNECTION_STRING")
DB_SCHEMA = os.getenv("DB_SCHEMA")

# Open AI Config
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL_NAME = os.getenv("OPENAI_MODEL_NAME", "gpt-4o-mini")
OPENAI_TEMP = os.getenv("OPENAI_TEMP", 0.1)
OPENAI_MAX_TOKENS = os.getenv("OPENAI_MAX_TOKENS", 4096)

# Text Tract Config
# The `TEXTTRACT` section in the code is configuring settings related to text extraction using a
# service or library. It includes parameters such as maximum retries, connection timeout, read
# timeout, access key ID, secret access key, region, and bucket name for text extraction. These
# settings are likely used to interact with a text extraction service or API to extract text from
# documents or images.
TEXTTRACT_MAX_RETRIES = os.getenv("TEXTTRACT_MAX_RETRIES", 3)
TEXTTRACT_CONNECT_TIMEOUT = os.getenv("TEXTTRACT_CONNECT_TIMEOUT", 10)
TEXTTRACT_READ_TIMEOUT = os.getenv("TEXTTRACT_READ_TIMEOUT", 60)
TEXTTRACT_ACCESS_KEY_ID = os.getenv("TEXTTRACT_ACCESS_KEY_ID")
TEXTTRACT_SECRET_ACCESS_KEY = os.getenv("TEXTTRACT_SECRET_ACCESS_KEY")
TEXTTRACT_REGION = os.getenv("REGION_TEXTTRACT", "us-east-1")
TEXTTRACT_BUCKET_NAME = os.getenv("TEXTTRACT_BUCKET")

# Debug Config
DEBUG_STR = os.getenv("DEBUG", "False")
DEBUG = DEBUG_STR.lower() in ("true", "1", "t")

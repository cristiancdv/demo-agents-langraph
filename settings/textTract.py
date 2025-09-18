import boto3
from botocore.client import Config
from settings.settings import (
    TEXTTRACT_MAX_RETRIES,
    TEXTTRACT_CONNECT_TIMEOUT,
    TEXTTRACT_READ_TIMEOUT,
    TEXTTRACT_ACCESS_KEY_ID,
    TEXTTRACT_SECRET_ACCESS_KEY,
    TEXTTRACT_REGION,
    TEXTTRACT_BUCKET_NAME,
    DEBUG,
)
from urllib.parse import urlparse


class TextTract:
    def __init__(self) -> None:
        self.region = TEXTTRACT_REGION
        self.retries = {"max_attempts": int(TEXTTRACT_MAX_RETRIES)}
        self.connect_timeout = int(TEXTTRACT_CONNECT_TIMEOUT)
        self.read_timeout = int(TEXTTRACT_READ_TIMEOUT)
        self.aws_access_key_id = TEXTTRACT_ACCESS_KEY_ID
        self.aws_secret_access_key = TEXTTRACT_SECRET_ACCESS_KEY
        self.bucket_name = TEXTTRACT_BUCKET_NAME

    def get_client(self):
        config = Config(
            region_name=self.region,
            retries=self.retries,
            connect_timeout=self.connect_timeout,
            read_timeout=self.read_timeout,
        )
        if DEBUG:
            return boto3.client(
                "textract",
                aws_access_key_id=self.aws_access_key_id,
                aws_secret_access_key=self.aws_secret_access_key,
                region_name=self.region,
                config=config,
            )
        else:
            return boto3.client("textract", region_name=self.region, config=config)

    def get_extracted_text(self, image_path: str):
        client = self.get_client()

        if image_path.startswith("s3://"):
            # Parse S3 URI
            parsed_url = urlparse(image_path)
            bucket_name = parsed_url.netloc
            object_key = parsed_url.path.lstrip("/")

            if not bucket_name or not object_key:
                raise ValueError(f"No se pudo parsear la URI S3: {image_path}")

            response = client.detect_document_text(
                Document={"S3Object": {"Bucket": bucket_name, "Name": object_key}}
            )
        else:
            # Si no es S3, lanzar un error o manejarlo según necesidad
            raise ValueError(
                f"La ruta proporcionada no es una URI S3 válida: {image_path}"
            )

        return response

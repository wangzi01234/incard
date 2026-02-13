"""MinIO storage client for file management"""
from io import BytesIO
from typing import Optional

from minio import Minio
from minio.error import S3Error

from app.core.config import settings


class StorageClient:
    """MinIO storage client"""

    def __init__(self) -> None:
        self.client = Minio(
            settings.minio_endpoint,
            access_key=settings.minio_access_key,
            secret_key=settings.minio_secret_key,
            secure=settings.minio_secure,
        )
        self.bucket = settings.minio_bucket
        self._ensure_bucket()

    def _ensure_bucket(self) -> None:
        """Ensure bucket exists"""
        if not self.client.bucket_exists(self.bucket):
            self.client.make_bucket(self.bucket)

    async def upload_file(
        self, file_data: bytes, filename: str, content_type: str
    ) -> str:
        """Upload a file and return its URL"""
        file_stream = BytesIO(file_data)
        self.client.put_object(
            self.bucket,
            filename,
            file_stream,
            length=len(file_data),
            content_type=content_type,
        )
        return f"/storage/{filename}"

    async def delete_file(self, filename: str) -> None:
        """Delete a file"""
        try:
            self.client.remove_object(self.bucket, filename)
        except S3Error:
            pass

    async def get_file_url(self, filename: str, expires: int = 3600) -> str:
        """Get a presigned URL for a file"""
        return self.client.presigned_get_object(self.bucket, filename, expires=expires)

    async def get_file(self, filename: str) -> Optional[bytes]:
        """Get file data"""
        try:
            response = self.client.get_object(self.bucket, filename)
            return response.read()
        except S3Error:
            return None


storage = StorageClient()

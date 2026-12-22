import uuid
from pathlib import Path


def build_upload_path(folder, filename):
    extension = Path(filename).suffix.lower()
    return f"articles/{folder}/{uuid.uuid4().hex}{extension}"


def album_cover_path(instance, filename):
    return build_upload_path("albums", filename)


def artist_photo_path(instance, filename):
    return build_upload_path("artists", filename)
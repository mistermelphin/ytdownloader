import re
from urllib.parse import urlparse, parse_qs

_YOUTUBE_HOSTS = {
    "www.youtube.com",
    "youtube.com",
    "m.youtube.com",
    "youtu.be",
}

_VIDEO_ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")


class ValidationError(Exception):
    pass


def validate_url(url: str) -> str:
    """Validate a YouTube URL and return the video ID.

    Raises ValidationError with a user-friendly message on failure.
    """
    try:
        parsed = urlparse(url)
    except Exception:
        raise ValidationError(f"Некорректный URL: {url}")

    if not parsed.scheme or not parsed.netloc:
        raise ValidationError(f"Некорректный URL: {url}")

    host = parsed.hostname or ""
    if host not in _YOUTUBE_HOSTS:
        raise ValidationError(
            f"URL не является ссылкой на YouTube: {url}"
        )

    video_id = _extract_video_id(parsed)
    if not video_id or not _VIDEO_ID_RE.match(video_id):
        raise ValidationError(
            f"Не удалось извлечь ID видео из URL: {url}"
        )

    return video_id


def _extract_video_id(parsed) -> str | None:
    host = parsed.hostname or ""

    if host == "youtu.be":
        # https://youtu.be/VIDEO_ID
        path = parsed.path.lstrip("/")
        return path.split("/")[0] if path else None

    if host in ("www.youtube.com", "youtube.com", "m.youtube.com"):
        path = parsed.path

        # /watch?v=VIDEO_ID
        if path == "/watch":
            qs = parse_qs(parsed.query)
            ids = qs.get("v")
            return ids[0] if ids else None

        # /embed/VIDEO_ID
        if path.startswith("/embed/"):
            return path[len("/embed/"):].split("/")[0]

        # /shorts/VIDEO_ID
        if path.startswith("/shorts/"):
            return path[len("/shorts/"):].split("/")[0]

    return None

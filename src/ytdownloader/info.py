from dataclasses import dataclass

import yt_dlp


class VideoInfoError(Exception):
    pass


@dataclass
class QualityOption:
    label: str
    format_id: str
    resolution: str
    filesize_approx: int | None
    codec: str


@dataclass
class VideoInfo:
    title: str
    duration: int  # seconds
    quality_options: list[QualityOption]


def fetch_video_info(video_id: str) -> VideoInfo:
    """Fetch video metadata and available quality options from YouTube."""
    url = f"https://www.youtube.com/watch?v={video_id}"

    ydl_opts = {
        "quiet": True,
        "no_warnings": True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
    except yt_dlp.utils.DownloadError as e:
        msg = str(e)
        if "Private video" in msg:
            raise VideoInfoError("Видео является приватным и недоступно для просмотра.")
        if "Video unavailable" in msg or "is not available" in msg:
            raise VideoInfoError("Видео не найдено или недоступно.")
        if "age" in msg.lower() and "restrict" in msg.lower():
            raise VideoInfoError("Видео имеет возрастные ограничения и не может быть загружено.")
        raise VideoInfoError(f"Не удалось получить информацию о видео: {msg}")

    title = info.get("title", "video")
    duration = info.get("duration", 0) or 0

    quality_options = _build_quality_options(info.get("formats", []))

    return VideoInfo(
        title=title,
        duration=duration,
        quality_options=quality_options,
    )


def _build_quality_options(formats: list[dict]) -> list[QualityOption]:
    """Filter and group formats into user-friendly quality options."""
    seen_resolutions: dict[str, QualityOption] = {}

    for fmt in formats:
        # Skip audio-only and formats without resolution
        height = fmt.get("height")
        if not height:
            continue

        vcodec = fmt.get("vcodec", "none")
        if vcodec == "none":
            continue

        resolution = f"{height}p"
        filesize = fmt.get("filesize") or fmt.get("filesize_approx")
        codec = vcodec.split(".")[0]
        format_id = fmt.get("format_id", "")

        # Prefer formats with audio, or higher filesize (better quality)
        acodec = fmt.get("acodec", "none")
        has_audio = acodec != "none"

        is_h264 = codec == "avc1"

        existing = seen_resolutions.get(resolution)
        if existing is None:
            seen_resolutions[resolution] = QualityOption(
                label=resolution,
                format_id=format_id,
                resolution=resolution,
                filesize_approx=filesize,
                codec=codec,
            )
        else:
            # Prefer H.264 (avc1) for maximum player compatibility,
            # then formats with audio, then larger filesize
            existing_is_h264 = existing.codec == "avc1"
            if (is_h264 and not existing_is_h264) or has_audio:
                seen_resolutions[resolution] = QualityOption(
                    label=resolution,
                    format_id=format_id,
                    resolution=resolution,
                    filesize_approx=filesize,
                    codec=codec,
                )

    # Sort by resolution height descending
    options = sorted(
        seen_resolutions.values(),
        key=lambda o: int(o.resolution.rstrip("p")),
        reverse=True,
    )

    return options


def format_duration(seconds: int) -> str:
    """Format duration in seconds to HH:MM:SS or MM:SS."""
    hours, remainder = divmod(seconds, 3600)
    minutes, secs = divmod(remainder, 60)
    if hours:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    return f"{minutes}:{secs:02d}"


def format_filesize(size_bytes: int | None) -> str:
    """Format file size to human-readable string."""
    if not size_bytes:
        return "размер неизвестен"
    if size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.0f} KB"
    if size_bytes < 1024 * 1024 * 1024:
        return f"{size_bytes / (1024 * 1024):.1f} MB"
    return f"{size_bytes / (1024 * 1024 * 1024):.2f} GB"

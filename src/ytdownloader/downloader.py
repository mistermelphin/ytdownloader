import os
import re
import shutil
import sys

import click
import yt_dlp


class DownloadError(Exception):
    pass


def check_ffmpeg() -> bool:
    """Check if ffmpeg is available on the system."""
    return shutil.which("ffmpeg") is not None


def sanitize_filename(title: str) -> str:
    """Sanitize a video title for use as a filesystem-safe filename."""
    # Remove or replace characters unsafe for filesystems
    sanitized = re.sub(r'[<>:"/\\|?*]', "", title)
    # Replace control characters and leading/trailing whitespace
    sanitized = re.sub(r"[\x00-\x1f]", "", sanitized)
    sanitized = sanitized.strip(". ")
    # Collapse multiple spaces
    sanitized = re.sub(r"\s+", " ", sanitized)
    return sanitized or "video"


def resolve_output_path(directory: str, title: str) -> str:
    """Resolve the output file path, handling duplicates with numeric suffix."""
    base = sanitize_filename(title)
    path = os.path.join(directory, f"{base}.mp4")

    if not os.path.exists(path):
        return path

    counter = 1
    while True:
        path = os.path.join(directory, f"{base} ({counter}).mp4")
        if not os.path.exists(path):
            return path
        counter += 1


def download_video(
    video_id: str,
    format_id: str,
    output_path: str,
) -> str:
    """Download a video and return the final file path."""
    url = f"https://www.youtube.com/watch?v={video_id}"

    # Remove .mp4 extension for yt-dlp template (it adds the extension)
    output_template = output_path
    if output_template.endswith(".mp4"):
        output_template = output_template[:-4]

    ydl_opts = {
        "format": f"{format_id}+bestaudio/best",
        "outtmpl": output_template + ".%(ext)s",
        "merge_output_format": "mp4",
        # Re-encode to H.264+AAC for universal player compatibility (QuickTime, etc.)
        "postprocessor_args": [
            "-c:v", "libx264", "-crf", "18", "-preset", "fast",
            "-c:a", "aac", "-b:a", "192k",
        ],
        "quiet": True,
        "no_warnings": True,
        "progress_hooks": [_progress_hook],
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
    except yt_dlp.utils.DownloadError as e:
        # Clean up partial files
        _cleanup_partial(output_path)
        raise DownloadError(f"Ошибка загрузки: {e}")

    # Find the actual output file (yt-dlp may change extension)
    if os.path.exists(output_path):
        return output_path

    # Try without extension matching
    base = output_template
    for ext in (".mp4", ".mkv", ".webm"):
        candidate = base + ext
        if os.path.exists(candidate):
            return candidate

    return output_path


def _progress_hook(d: dict) -> None:
    """Display download progress."""
    if d["status"] == "downloading":
        total = d.get("total_bytes") or d.get("total_bytes_estimate") or 0
        downloaded = d.get("downloaded_bytes", 0)
        speed = d.get("speed")
        eta = d.get("eta")

        if total > 0:
            pct = downloaded / total * 100
            total_str = _format_size(total)
            dl_str = _format_size(downloaded)
            speed_str = f"{_format_size(int(speed))}/s" if speed else "..."
            eta_str = _format_eta(eta) if eta else "..."

            bar_width = 30
            filled = int(bar_width * downloaded / total)
            bar = "#" * filled + "-" * (bar_width - filled)

            line = f"\r  [{bar}] {pct:5.1f}% | {dl_str}/{total_str} | {speed_str} | ETA: {eta_str}"
            click.echo(line, nl=False)
        else:
            dl_str = _format_size(downloaded)
            speed_str = f"{_format_size(int(speed))}/s" if speed else "..."
            click.echo(f"\r  Загружено: {dl_str} | {speed_str}", nl=False)

    elif d["status"] == "finished":
        click.echo()


def _format_size(size_bytes: int) -> str:
    if size_bytes < 1024:
        return f"{size_bytes} B"
    if size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.0f} KB"
    if size_bytes < 1024 * 1024 * 1024:
        return f"{size_bytes / (1024 * 1024):.1f} MB"
    return f"{size_bytes / (1024 * 1024 * 1024):.2f} GB"


def _format_eta(seconds: int) -> str:
    if seconds < 60:
        return f"{seconds}s"
    minutes, secs = divmod(seconds, 60)
    return f"{minutes}m {secs}s"


def _cleanup_partial(output_path: str) -> None:
    """Remove partial download files."""
    base = output_path.rsplit(".", 1)[0] if "." in output_path else output_path
    for ext in (".mp4", ".mp4.part", ".webm", ".webm.part", ".mkv", ".mkv.part", ".f*.mp4", ".f*.webm"):
        path = base + ext
        if os.path.exists(path):
            try:
                os.remove(path)
            except OSError:
                pass

import os
import sys

import click

from ytdownloader.validator import validate_url, ValidationError
from ytdownloader.info import (
    fetch_video_info,
    format_duration,
    format_filesize,
    VideoInfoError,
)
from ytdownloader.downloader import (
    check_ffmpeg,
    download_video,
    resolve_output_path,
    DownloadError,
)


@click.command()
@click.argument("url")
@click.option(
    "-o", "--output",
    type=click.Path(file_okay=False, resolve_path=True),
    default=None,
    help="Директория для сохранения файла (по умолчанию — текущая).",
)
def main(url: str, output: str | None) -> None:
    """Download a YouTube video in MP4 format.

    URL is the YouTube video link to download.
    """
    try:
        _run(url, output)
    except KeyboardInterrupt:
        click.echo("\n\n  Загрузка отменена пользователем.")
        sys.exit(130)


def _run(url: str, output_dir: str | None) -> None:
    # Check ffmpeg
    if not check_ffmpeg():
        click.echo("Ошибка: ffmpeg не найден в системе.", err=True)
        click.echo("ffmpeg необходим для объединения аудио и видео потоков.", err=True)
        click.echo("Установка:", err=True)
        click.echo("  macOS:  brew install ffmpeg", err=True)
        click.echo("  Ubuntu: sudo apt install ffmpeg", err=True)
        click.echo("  Windows: https://ffmpeg.org/download.html", err=True)
        sys.exit(1)

    # Validate URL
    try:
        video_id = validate_url(url)
    except ValidationError as e:
        click.echo(f"Ошибка: {e}", err=True)
        sys.exit(1)

    # Fetch video info
    click.echo(f"Получение информации о видео...")
    try:
        info = fetch_video_info(video_id)
    except VideoInfoError as e:
        click.echo(f"Ошибка: {e}", err=True)
        sys.exit(1)

    # Display metadata
    click.echo(f"\n  Название: {info.title}")
    click.echo(f"  Длительность: {format_duration(info.duration)}")

    if not info.quality_options:
        click.echo("Ошибка: не найдено доступных форматов для загрузки.", err=True)
        sys.exit(1)

    # Quality selection
    if len(info.quality_options) == 1:
        selected = info.quality_options[0]
        click.echo(f"\n  Доступно одно качество: {selected.resolution} ({selected.codec}, {format_filesize(selected.filesize_approx)})")
    else:
        click.echo("\n  Доступные варианты качества:")
        for i, opt in enumerate(info.quality_options, 1):
            size_str = format_filesize(opt.filesize_approx)
            click.echo(f"    {i}. {opt.resolution} ({opt.codec}, {size_str})")

        choice = click.prompt(
            "\n  Выберите качество",
            type=click.IntRange(1, len(info.quality_options)),
            default=1,
        )
        selected = info.quality_options[choice - 1]

    # Resolve output path
    dest = output_dir or os.getcwd()
    if not os.path.isdir(dest):
        os.makedirs(dest, exist_ok=True)
    output_path = resolve_output_path(dest, info.title)

    # Download
    click.echo(f"\n  Загрузка: {selected.resolution} ({selected.codec})...")
    try:
        final_path = download_video(video_id, selected.format_id, output_path)
    except DownloadError as e:
        click.echo(f"\nОшибка: {e}", err=True)
        sys.exit(1)

    # Done
    if os.path.exists(final_path):
        size = os.path.getsize(final_path)
        click.echo(f"\n  Готово! Сохранено: {os.path.basename(final_path)} ({format_filesize(size)})")
        click.echo(f"  Путь: {os.path.abspath(final_path)}")
    else:
        click.echo(f"\n  Загрузка завершена: {os.path.basename(output_path)}")
        click.echo(f"  Путь: {os.path.abspath(output_path)}")


if __name__ == "__main__":
    main()

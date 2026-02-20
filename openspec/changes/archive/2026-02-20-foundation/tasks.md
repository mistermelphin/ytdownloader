## 1. Project Setup

- [x] 1.1 Initialize Python project with `uv init`, create `pyproject.toml` with metadata (name: ytdownloader, python: >=3.12)
- [x] 1.2 Create src-layout directory structure: `src/ytdownloader/` with `__init__.py`, `cli.py`, `validator.py`, `info.py`, `downloader.py`
- [x] 1.3 Add dependencies: `yt-dlp`, `click`
- [x] 1.4 Configure CLI entry point `ytdownloader` in pyproject.toml pointing to `ytdownloader.cli:main`

## 2. URL Validation (url-validation spec)

- [x] 2.1 Implement `validator.py`: regex-based YouTube URL validation supporting all formats (youtube.com/watch, youtu.be, youtube.com/embed, m.youtube.com)
- [x] 2.2 Implement video ID extraction from any supported URL format
- [x] 2.3 Add error handling: clear messages for invalid URLs, non-YouTube URLs, and malformed input

## 3. Video Info & Quality Selection (quality-selection spec)

- [x] 3.1 Implement `info.py`: use yt-dlp `extract_info` to retrieve video metadata (title, duration) and available formats
- [x] 3.2 Filter and group formats into user-friendly quality options (resolution, estimated file size, codec)
- [x] 3.3 Handle video availability errors: private, deleted, age-restricted videos with clear messages
- [x] 3.4 Implement interactive quality selection in `cli.py` using `click.prompt` with numbered options
- [x] 3.5 Auto-select when only one quality option is available

## 4. Video Download (video-download spec)

- [x] 4.1 Implement `downloader.py`: download video using yt-dlp with selected format, output as MP4
- [x] 4.2 Implement progress hook: display progress bar with percentage, speed, downloaded/total size, ETA
- [x] 4.3 Sanitize video title for filesystem-safe filename
- [x] 4.4 Handle duplicate filenames by appending numeric suffix
- [x] 4.5 Check ffmpeg availability at startup; display install instructions if missing

## 5. CLI Integration & Error Handling

- [x] 5.1 Wire up `cli.py` main flow: parse URL argument -> validate -> fetch info -> select quality -> download
- [x] 5.2 Handle Ctrl+C gracefully: cleanup partial files, display cancellation message
- [x] 5.3 Handle network errors with user-friendly messages and partial file cleanup

## 6. Testing

- [x] 6.1 Unit tests for URL validation (all supported formats, invalid URLs, edge cases)
- [x] 6.2 Unit tests for filename sanitization and duplicate handling
- [x] 6.3 Unit tests for format filtering and quality option grouping

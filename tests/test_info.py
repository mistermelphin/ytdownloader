from ytdownloader.info import (
    _build_quality_options,
    format_duration,
    format_filesize,
)


class TestBuildQualityOptions:
    """Tests for format filtering and quality option grouping."""

    def test_filters_audio_only(self):
        formats = [
            {"height": None, "vcodec": "none", "acodec": "mp4a", "format_id": "140"},
        ]
        assert _build_quality_options(formats) == []

    def test_filters_no_height(self):
        formats = [
            {"vcodec": "avc1", "format_id": "1"},
        ]
        assert _build_quality_options(formats) == []

    def test_groups_by_resolution(self):
        formats = [
            {"height": 1080, "vcodec": "avc1.123", "acodec": "none", "format_id": "137", "filesize": 100},
            {"height": 1080, "vcodec": "avc1.456", "acodec": "mp4a", "format_id": "138", "filesize": 200},
            {"height": 720, "vcodec": "avc1.123", "acodec": "mp4a", "format_id": "22", "filesize": 50},
        ]
        options = _build_quality_options(formats)
        assert len(options) == 2
        assert options[0].resolution == "1080p"
        assert options[1].resolution == "720p"

    def test_prefers_format_with_audio(self):
        formats = [
            {"height": 720, "vcodec": "avc1", "acodec": "none", "format_id": "1", "filesize": 300},
            {"height": 720, "vcodec": "avc1", "acodec": "mp4a", "format_id": "2", "filesize": 100},
        ]
        options = _build_quality_options(formats)
        assert len(options) == 1
        assert options[0].format_id == "2"

    def test_sorted_descending_by_resolution(self):
        formats = [
            {"height": 360, "vcodec": "avc1", "acodec": "mp4a", "format_id": "1"},
            {"height": 1080, "vcodec": "avc1", "acodec": "mp4a", "format_id": "2"},
            {"height": 720, "vcodec": "avc1", "acodec": "mp4a", "format_id": "3"},
        ]
        options = _build_quality_options(formats)
        resolutions = [o.resolution for o in options]
        assert resolutions == ["1080p", "720p", "360p"]

    def test_codec_extracted_before_dot(self):
        formats = [
            {"height": 720, "vcodec": "vp9.0", "acodec": "mp4a", "format_id": "1"},
        ]
        options = _build_quality_options(formats)
        assert options[0].codec == "vp9"

    def test_empty_formats(self):
        assert _build_quality_options([]) == []


class TestFormatDuration:
    def test_seconds_only(self):
        assert format_duration(45) == "0:45"

    def test_minutes_and_seconds(self):
        assert format_duration(125) == "2:05"

    def test_hours(self):
        assert format_duration(3661) == "1:01:01"


class TestFormatFilesize:
    def test_none(self):
        assert format_filesize(None) == "размер неизвестен"

    def test_zero(self):
        assert format_filesize(0) == "размер неизвестен"

    def test_kilobytes(self):
        assert format_filesize(500 * 1024) == "500 KB"

    def test_megabytes(self):
        assert format_filesize(150 * 1024 * 1024) == "150.0 MB"

    def test_gigabytes(self):
        assert format_filesize(2 * 1024 * 1024 * 1024) == "2.00 GB"

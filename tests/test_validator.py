import pytest

from ytdownloader.validator import validate_url, ValidationError


class TestValidateUrl:
    """Tests for YouTube URL validation and video ID extraction."""

    # --- Valid URLs ---

    def test_standard_youtube_url(self):
        assert validate_url("https://www.youtube.com/watch?v=dQw4w9WgXcQ") == "dQw4w9WgXcQ"

    def test_youtube_without_www(self):
        assert validate_url("https://youtube.com/watch?v=dQw4w9WgXcQ") == "dQw4w9WgXcQ"

    def test_short_url(self):
        assert validate_url("https://youtu.be/dQw4w9WgXcQ") == "dQw4w9WgXcQ"

    def test_embed_url(self):
        assert validate_url("https://www.youtube.com/embed/dQw4w9WgXcQ") == "dQw4w9WgXcQ"

    def test_mobile_url(self):
        assert validate_url("https://m.youtube.com/watch?v=dQw4w9WgXcQ") == "dQw4w9WgXcQ"

    def test_url_with_extra_params(self):
        assert validate_url("https://www.youtube.com/watch?v=dQw4w9WgXcQ&t=120&list=PLtest") == "dQw4w9WgXcQ"

    def test_url_with_hyphen_in_id(self):
        assert validate_url("https://www.youtube.com/watch?v=abc-def_123") == "abc-def_123"

    def test_url_with_underscore_in_id(self):
        assert validate_url("https://youtu.be/abc_def-123") == "abc_def-123"

    # --- Invalid URLs ---

    def test_non_youtube_url(self):
        with pytest.raises(ValidationError, match="не является ссылкой на YouTube"):
            validate_url("https://vimeo.com/123456")

    def test_malformed_url(self):
        with pytest.raises(ValidationError, match="Некорректный URL"):
            validate_url("not-a-url")

    def test_empty_string(self):
        with pytest.raises(ValidationError, match="Некорректный URL"):
            validate_url("")

    def test_youtube_url_without_video_id(self):
        with pytest.raises(ValidationError, match="Не удалось извлечь ID видео"):
            validate_url("https://www.youtube.com/watch")

    def test_youtube_url_with_empty_v_param(self):
        with pytest.raises(ValidationError, match="Не удалось извлечь ID видео"):
            validate_url("https://www.youtube.com/watch?v=")

    def test_youtube_channel_url(self):
        with pytest.raises(ValidationError, match="Не удалось извлечь ID видео"):
            validate_url("https://www.youtube.com/@channel")

    def test_http_url_works(self):
        # http should also be accepted
        assert validate_url("http://www.youtube.com/watch?v=dQw4w9WgXcQ") == "dQw4w9WgXcQ"

import os
import tempfile

from ytdownloader.downloader import sanitize_filename, resolve_output_path


class TestSanitizeFilename:
    """Tests for filename sanitization."""

    def test_normal_title(self):
        assert sanitize_filename("My Video Title") == "My Video Title"

    def test_special_characters_removed(self):
        assert sanitize_filename('Video: "The Best" <2024>') == "Video The Best 2024"

    def test_pipe_and_question_mark(self):
        assert sanitize_filename("What? | Why!") == "What Why!"

    def test_backslash_and_forward_slash(self):
        assert sanitize_filename("path/to\\video") == "pathtovideo"

    def test_leading_trailing_dots_and_spaces(self):
        assert sanitize_filename("  ...video...  ") == "video"

    def test_multiple_spaces_collapsed(self):
        assert sanitize_filename("too   many    spaces") == "too many spaces"

    def test_empty_after_sanitize_returns_video(self):
        assert sanitize_filename(':::""/\\') == "video"

    def test_control_characters_removed(self):
        assert sanitize_filename("video\x00title\x1f") == "videotitle"


class TestResolveOutputPath:
    """Tests for duplicate filename handling."""

    def test_no_conflict(self):
        with tempfile.TemporaryDirectory() as d:
            path = resolve_output_path(d, "My Video")
            assert path == os.path.join(d, "My Video.mp4")

    def test_first_duplicate(self):
        with tempfile.TemporaryDirectory() as d:
            # Create existing file
            open(os.path.join(d, "My Video.mp4"), "w").close()
            path = resolve_output_path(d, "My Video")
            assert path == os.path.join(d, "My Video (1).mp4")

    def test_multiple_duplicates(self):
        with tempfile.TemporaryDirectory() as d:
            open(os.path.join(d, "My Video.mp4"), "w").close()
            open(os.path.join(d, "My Video (1).mp4"), "w").close()
            path = resolve_output_path(d, "My Video")
            assert path == os.path.join(d, "My Video (2).mp4")

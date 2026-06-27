"""Comprehensive tests for file_helpers (previously 0% coverage)."""

import pytest

from src.utils.file_helpers import (
    dict_to_csv_string,
    ensure_extension,
    generate_unique_filename,
    get_file_extension,
    human_readable_size,
    is_hidden_file,
    normalize_path,
    parse_csv_string,
    safe_json_loads,
    split_path_components,
)


class TestGetFileExtension:
    def test_common_extension(self):
        assert get_file_extension("file.txt") == "txt"

    def test_double_extension(self):
        assert get_file_extension("archive.tar.gz") == "gz"

    def test_no_extension(self):
        assert get_file_extension("Makefile") == ""

    def test_dotfile(self):
        assert get_file_extension(".gitignore") == ""

    def test_full_path(self):
        assert get_file_extension("/home/user/doc.pdf") == "pdf"


class TestNormalizePath:
    def test_double_slashes(self):
        assert normalize_path("/home//user") == "/home/user"

    def test_dot_segments(self):
        assert normalize_path("/home/user/../other") == "/home/other"

    def test_current_dir(self):
        assert normalize_path("/home/./user") == "/home/user"

    def test_trailing_slash(self):
        assert normalize_path("/home/user/") == "/home/user"


class TestIsHiddenFile:
    def test_hidden(self):
        assert is_hidden_file(".gitignore") is True

    def test_not_hidden(self):
        assert is_hidden_file("readme.md") is False

    def test_hidden_in_path(self):
        assert is_hidden_file("/home/user/.config") is True

    def test_dot_only(self):
        assert is_hidden_file(".") is False


class TestHumanReadableSize:
    def test_bytes(self):
        assert human_readable_size(500) == "500 B"

    def test_zero(self):
        assert human_readable_size(0) == "0 B"

    def test_kilobytes(self):
        assert human_readable_size(1024) == "1 KB"

    def test_megabytes(self):
        assert human_readable_size(1048576) == "1 MB"

    def test_gigabytes(self):
        assert human_readable_size(1073741824) == "1 GB"

    def test_fractional(self):
        result = human_readable_size(1500)
        assert "KB" in result

    def test_negative(self):
        with pytest.raises(ValueError, match="size cannot be negative"):
            human_readable_size(-1)

    def test_terabytes(self):
        assert human_readable_size(1024**4) == "1 TB"

    def test_petabytes(self):
        assert human_readable_size(1024**5) == "1 PB"


class TestParseCsvString:
    def test_basic(self):
        result = parse_csv_string("a,b,c\n1,2,3")
        assert result == [["a", "b", "c"], ["1", "2", "3"]]

    def test_custom_delimiter(self):
        result = parse_csv_string("a;b;c\n1;2;3", delimiter=";")
        assert result == [["a", "b", "c"], ["1", "2", "3"]]

    def test_empty(self):
        result = parse_csv_string("")
        assert result == []

    def test_quoted_fields(self):
        result = parse_csv_string('"hello, world",test')
        assert result == [["hello, world", "test"]]


class TestDictToCsvString:
    def test_basic(self):
        data = [{"name": "Alice", "age": "30"}, {"name": "Bob", "age": "25"}]
        result = dict_to_csv_string(data)
        assert "name,age" in result
        assert "Alice,30" in result
        assert "Bob,25" in result

    def test_empty(self):
        assert dict_to_csv_string([]) == ""

    def test_custom_delimiter(self):
        data = [{"a": "1", "b": "2"}]
        result = dict_to_csv_string(data, delimiter=";")
        assert "a;b" in result


class TestSafeJsonLoads:
    def test_valid_json(self):
        assert safe_json_loads('{"key": "value"}') == {"key": "value"}

    def test_invalid_json(self):
        assert safe_json_loads("not json") is None

    def test_custom_default(self):
        assert safe_json_loads("bad", default={}) == {}

    def test_none_input(self):
        assert safe_json_loads(None) is None

    def test_array(self):
        assert safe_json_loads("[1, 2, 3]") == [1, 2, 3]


class TestSplitPathComponents:
    def test_absolute_path(self):
        result = split_path_components("/home/user/file.txt")
        assert result == ["/", "home", "user", "file.txt"]

    def test_relative_path(self):
        result = split_path_components("src/utils/helpers.py")
        assert result == ["src", "utils", "helpers.py"]

    def test_single_component(self):
        result = split_path_components("file.txt")
        assert result == ["file.txt"]

    def test_root_only(self):
        result = split_path_components("/")
        assert result == ["/"]

    def test_deep_path(self):
        result = split_path_components("/a/b/c/d")
        assert result == ["/", "a", "b", "c", "d"]


class TestEnsureExtension:
    def test_missing_extension(self):
        assert ensure_extension("report", ".pdf") == "report.pdf"

    def test_already_has_extension(self):
        assert ensure_extension("report.pdf", ".pdf") == "report.pdf"

    def test_without_dot(self):
        assert ensure_extension("report", "pdf") == "report.pdf"

    def test_different_extension(self):
        assert ensure_extension("report.txt", ".pdf") == "report.txt.pdf"


class TestGenerateUniqueFilename:
    def test_no_conflict(self):
        assert generate_unique_filename("file.txt", []) == "file.txt"

    def test_with_conflict(self):
        result = generate_unique_filename("file.txt", ["file.txt"])
        assert result == "file_1.txt"

    def test_multiple_conflicts(self):
        existing = ["file.txt", "file_1.txt", "file_2.txt"]
        result = generate_unique_filename("file.txt", existing)
        assert result == "file_3.txt"

    def test_no_extension(self):
        result = generate_unique_filename("Makefile", ["Makefile"])
        assert result == "Makefile_1"

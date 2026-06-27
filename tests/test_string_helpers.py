"""Comprehensive tests for string_helpers (previously 27% coverage)."""

import pytest

from src.utils.string_helpers import (
    camel_to_snake,
    capitalize_words,
    count_vowels,
    extract_emails,
    find_common_prefix,
    is_palindrome,
    reverse_string,
    slugify,
    snake_to_camel,
    truncate,
    wrap_text,
)


class TestReverseString:
    def test_basic(self):
        assert reverse_string("hello") == "olleh"

    def test_empty(self):
        assert reverse_string("") == ""

    def test_single_char(self):
        assert reverse_string("a") == "a"

    def test_palindrome(self):
        assert reverse_string("madam") == "madam"


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_with_spaces(self):
        assert is_palindrome("A man a plan a canal Panama") is True

    def test_empty(self):
        assert is_palindrome("") is True

    def test_with_punctuation(self):
        assert is_palindrome("Was it a car or a cat I saw?") is True


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_empty(self):
        assert capitalize_words("") == ""

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hi", 10) == "hi"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_custom_suffix(self):
        assert truncate("hello world", 8, suffix="~") == "hello w~"

    def test_max_length_zero(self):
        assert truncate("hello", 0) == ""

    def test_max_length_less_than_suffix(self):
        assert truncate("hello world", 2) == "he"

    def test_negative_max_length(self):
        with pytest.raises(ValueError, match="max_length must be non-negative"):
            truncate("hello", -1)

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"


class TestCountVowels:
    def test_basic(self):
        assert count_vowels("hello") == 2

    def test_no_vowels(self):
        assert count_vowels("rhythm") == 0

    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5

    def test_uppercase(self):
        assert count_vowels("HELLO") == 2

    def test_empty(self):
        assert count_vowels("") == 0


class TestSnakeToCamel:
    def test_basic(self):
        assert snake_to_camel("hello_world") == "helloWorld"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"

    def test_multiple_words(self):
        assert snake_to_camel("get_user_name") == "getUserName"


class TestCamelToSnake:
    def test_basic(self):
        assert camel_to_snake("helloWorld") == "hello_world"

    def test_single_word(self):
        assert camel_to_snake("hello") == "hello"

    def test_multiple_words(self):
        assert camel_to_snake("getUserName") == "get_user_name"

    def test_starts_with_uppercase(self):
        assert camel_to_snake("HelloWorld") == "hello_world"


class TestExtractEmails:
    def test_single_email(self):
        assert extract_emails("Contact user@example.com for info") == [
            "user@example.com"
        ]

    def test_multiple_emails(self):
        result = extract_emails("a@b.com and c@d.org")
        assert result == ["a@b.com", "c@d.org"]

    def test_no_emails(self):
        assert extract_emails("no emails here") == []


class TestSlugify:
    def test_basic(self):
        assert slugify("Hello World") == "hello-world"

    def test_special_chars(self):
        assert slugify("Hello! World?") == "hello-world"

    def test_multiple_spaces(self):
        assert slugify("hello   world") == "hello-world"

    def test_underscores(self):
        assert slugify("hello_world") == "hello-world"

    def test_leading_trailing(self):
        assert slugify("  hello  ") == "hello"


class TestWrapText:
    def test_basic_wrap(self):
        result = wrap_text("hello world foo bar", 11)
        assert result == "hello world\nfoo bar"

    def test_no_wrap_needed(self):
        assert wrap_text("short", 20) == "short"

    def test_single_long_word(self):
        result = wrap_text("superlongword next", 5)
        assert "superlongword" in result

    def test_invalid_width(self):
        with pytest.raises(ValueError, match="width must be positive"):
            wrap_text("hello", 0)

    def test_empty(self):
        assert wrap_text("", 10) == ""


class TestFindCommonPrefix:
    def test_basic(self):
        assert find_common_prefix(["flower", "flow", "flight"]) == "fl"

    def test_no_common(self):
        assert find_common_prefix(["dog", "car", "bus"]) == ""

    def test_all_same(self):
        assert find_common_prefix(["abc", "abc", "abc"]) == "abc"

    def test_empty_list(self):
        assert find_common_prefix([]) == ""

    def test_single_item(self):
        assert find_common_prefix(["hello"]) == "hello"

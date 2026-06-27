"""Comprehensive tests for data_validators (previously 0% coverage)."""

import pytest

from src.utils.data_validators import (
    is_strong_password,
    is_valid_credit_card,
    is_valid_date,
    is_valid_email,
    is_valid_hex_color,
    is_valid_ipv4,
    is_valid_phone,
    is_valid_url,
    sanitize_html,
    validate_schema,
)


class TestIsValidEmail:
    def test_valid_email(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_with_plus(self):
        assert is_valid_email("user+tag@example.com") is True

    def test_valid_subdomain(self):
        assert is_valid_email("user@mail.example.co.uk") is True

    def test_missing_at(self):
        assert is_valid_email("userexample.com") is False

    def test_missing_domain(self):
        assert is_valid_email("user@") is False

    def test_empty(self):
        assert is_valid_email("") is False


class TestIsValidUrl:
    def test_valid_http(self):
        assert is_valid_url("http://example.com") is True

    def test_valid_https(self):
        assert is_valid_url("https://example.com") is True

    def test_with_path(self):
        assert is_valid_url("https://example.com/path/to/resource") is True

    def test_missing_protocol(self):
        assert is_valid_url("example.com") is False

    def test_ftp_protocol(self):
        assert is_valid_url("ftp://example.com") is False

    def test_empty(self):
        assert is_valid_url("") is False


class TestIsValidIpv4:
    def test_valid_ip(self):
        assert is_valid_ipv4("192.168.1.1") is True

    def test_all_zeros(self):
        assert is_valid_ipv4("0.0.0.0") is True

    def test_max_values(self):
        assert is_valid_ipv4("255.255.255.255") is True

    def test_out_of_range(self):
        assert is_valid_ipv4("256.0.0.1") is False

    def test_too_few_octets(self):
        assert is_valid_ipv4("192.168.1") is False

    def test_leading_zero(self):
        assert is_valid_ipv4("192.168.01.1") is False

    def test_non_numeric(self):
        assert is_valid_ipv4("abc.def.ghi.jkl") is False


class TestIsValidPhone:
    def test_ten_digits(self):
        assert is_valid_phone("5551234567") is True

    def test_with_dashes(self):
        assert is_valid_phone("555-123-4567") is True

    def test_with_parens(self):
        assert is_valid_phone("(555) 123-4567") is True

    def test_with_country_code(self):
        assert is_valid_phone("+15551234567") is True

    def test_with_one_prefix(self):
        assert is_valid_phone("15551234567") is True

    def test_too_short(self):
        assert is_valid_phone("12345") is False

    def test_too_long(self):
        assert is_valid_phone("123456789012") is False


class TestIsValidDate:
    def test_valid_iso_date(self):
        assert is_valid_date("2024-01-15") is True

    def test_invalid_date(self):
        assert is_valid_date("2024-13-01") is False

    def test_custom_format(self):
        assert is_valid_date("15/01/2024", "%d/%m/%Y") is True

    def test_wrong_format(self):
        assert is_valid_date("01-15-2024") is False

    def test_empty(self):
        assert is_valid_date("") is False


class TestIsStrongPassword:
    def test_strong_password(self):
        assert is_strong_password("Str0ng!Pass") is True

    def test_too_short(self):
        assert is_strong_password("Aa1!") is False

    def test_no_uppercase(self):
        assert is_strong_password("weak1pass!") is False

    def test_no_lowercase(self):
        assert is_strong_password("WEAK1PASS!") is False

    def test_no_digit(self):
        assert is_strong_password("WeakPass!") is False

    def test_no_special(self):
        assert is_strong_password("WeakPass1") is False


class TestValidateSchema:
    def test_valid_data(self):
        schema = {"name": str, "age": int}
        data = {"name": "Alice", "age": 30}
        assert validate_schema(data, schema) == []

    def test_missing_field(self):
        schema = {"name": str, "age": int}
        data = {"name": "Alice"}
        errors = validate_schema(data, schema)
        assert len(errors) == 1
        assert "missing required field: age" in errors[0]

    def test_wrong_type(self):
        schema = {"name": str, "age": int}
        data = {"name": "Alice", "age": "thirty"}
        errors = validate_schema(data, schema)
        assert len(errors) == 1
        assert "expected int" in errors[0]

    def test_empty_schema(self):
        assert validate_schema({"a": 1}, {}) == []


class TestIsValidCreditCard:
    def test_valid_visa(self):
        assert is_valid_credit_card("4111111111111111") is True

    def test_valid_with_spaces(self):
        assert is_valid_credit_card("4111 1111 1111 1111") is True

    def test_valid_with_dashes(self):
        assert is_valid_credit_card("4111-1111-1111-1111") is True

    def test_invalid_number(self):
        assert is_valid_credit_card("1234567890123456") is False

    def test_too_short(self):
        assert is_valid_credit_card("123") is False

    def test_non_numeric(self):
        assert is_valid_credit_card("abcdefghijklmnop") is False


class TestSanitizeHtml:
    def test_remove_tags(self):
        assert sanitize_html("<p>Hello</p>") == "Hello"

    def test_nested_tags(self):
        assert sanitize_html("<div><p>Hello</p></div>") == "Hello"

    def test_no_tags(self):
        assert sanitize_html("plain text") == "plain text"

    def test_self_closing(self):
        assert sanitize_html("line<br/>break") == "linebreak"

    def test_attributes(self):
        assert sanitize_html('<a href="url">link</a>') == "link"


class TestIsValidHexColor:
    def test_six_digit(self):
        assert is_valid_hex_color("#FF5733") is True

    def test_three_digit(self):
        assert is_valid_hex_color("#F00") is True

    def test_lowercase(self):
        assert is_valid_hex_color("#ff5733") is True

    def test_missing_hash(self):
        assert is_valid_hex_color("FF5733") is False

    def test_wrong_length(self):
        assert is_valid_hex_color("#FFFF") is False

    def test_invalid_chars(self):
        assert is_valid_hex_color("#GGGGGG") is False

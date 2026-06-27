"""Comprehensive tests for math_helpers (previously 43% coverage)."""

import pytest

from src.utils.math_helpers import (
    clamp,
    factorial,
    fibonacci,
    gcd,
    is_perfect_number,
    is_prime,
    lcm,
    linear_interpolation,
    mean,
    median,
    prime_factors,
    standard_deviation,
)


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_one(self):
        assert factorial(1) == 1

    def test_five(self):
        assert factorial(5) == 120

    def test_ten(self):
        assert factorial(10) == 3628800

    def test_negative(self):
        with pytest.raises(ValueError, match="not defined for negative"):
            factorial(-1)


class TestFibonacci:
    def test_zero(self):
        assert fibonacci(0) == []

    def test_one(self):
        assert fibonacci(1) == [0]

    def test_five(self):
        assert fibonacci(5) == [0, 1, 1, 2, 3]

    def test_ten(self):
        assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

    def test_negative(self):
        assert fibonacci(-1) == []


class TestIsPrime:
    def test_two(self):
        assert is_prime(2) is True

    def test_three(self):
        assert is_prime(3) is True

    def test_four(self):
        assert is_prime(4) is False

    def test_seventeen(self):
        assert is_prime(17) is True

    def test_one(self):
        assert is_prime(1) is False

    def test_zero(self):
        assert is_prime(0) is False

    def test_negative(self):
        assert is_prime(-5) is False

    def test_large_prime(self):
        assert is_prime(97) is True

    def test_even_composite(self):
        assert is_prime(100) is False

    def test_odd_composite(self):
        assert is_prime(9) is False


class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4

    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_same_numbers(self):
        assert gcd(5, 5) == 5

    def test_with_zero(self):
        assert gcd(5, 0) == 5

    def test_negative(self):
        assert gcd(-12, 8) == 4


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12

    def test_coprime(self):
        assert lcm(3, 7) == 21

    def test_with_zero(self):
        assert lcm(0, 5) == 0

    def test_same_numbers(self):
        assert lcm(5, 5) == 5

    def test_negative(self):
        assert lcm(-4, 6) == 12


class TestMean:
    def test_basic(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single_value(self):
        assert mean([42]) == 42.0

    def test_negative(self):
        assert mean([-1, 0, 1]) == 0.0

    def test_empty(self):
        with pytest.raises(ValueError, match="cannot calculate mean"):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([1, 3, 5]) == 3

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_unsorted(self):
        assert median([5, 1, 3]) == 3

    def test_single_value(self):
        assert median([42]) == 42

    def test_empty(self):
        with pytest.raises(ValueError, match="cannot calculate median"):
            median([])


class TestStandardDeviation:
    def test_basic(self):
        result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        assert abs(result - 2.0) < 0.01

    def test_identical_values(self):
        assert standard_deviation([5, 5, 5]) == 0.0

    def test_too_few_values(self):
        with pytest.raises(ValueError, match="need at least 2"):
            standard_deviation([1])


class TestClamp:
    def test_within_range(self):
        assert clamp(5, 0, 10) == 5

    def test_below_min(self):
        assert clamp(-5, 0, 10) == 0

    def test_above_max(self):
        assert clamp(15, 0, 10) == 10

    def test_at_boundaries(self):
        assert clamp(0, 0, 10) == 0
        assert clamp(10, 0, 10) == 10

    def test_invalid_range(self):
        with pytest.raises(ValueError, match="min_val must be <= max_val"):
            clamp(5, 10, 0)


class TestLinearInterpolation:
    def test_midpoint(self):
        assert linear_interpolation(0, 10, 0.5) == 5.0

    def test_start(self):
        assert linear_interpolation(0, 10, 0.0) == 0.0

    def test_end(self):
        assert linear_interpolation(0, 10, 1.0) == 10.0

    def test_extrapolation(self):
        assert linear_interpolation(0, 10, 2.0) == 20.0


class TestPrimeFactors:
    def test_prime_number(self):
        assert prime_factors(7) == [7]

    def test_composite(self):
        assert prime_factors(12) == [2, 2, 3]

    def test_large_composite(self):
        assert prime_factors(100) == [2, 2, 5, 5]

    def test_power_of_two(self):
        assert prime_factors(8) == [2, 2, 2]

    def test_invalid(self):
        with pytest.raises(ValueError, match="requires n >= 2"):
            prime_factors(1)


class TestIsPerfectNumber:
    def test_six(self):
        assert is_perfect_number(6) is True

    def test_twenty_eight(self):
        assert is_perfect_number(28) is True

    def test_not_perfect(self):
        assert is_perfect_number(10) is False

    def test_one(self):
        assert is_perfect_number(1) is False

    def test_zero(self):
        assert is_perfect_number(0) is False

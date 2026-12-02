def factorial(n):
    """Return n! for a non-negative integer n."""
    if n < 0:
        raise ValueError("Factorial is only defined here for non-negative integers.")

    result = 1
    for number in range(2, n + 1):
        result *= number
    return result


def is_prime(n):
    """Return whether n is a prime number."""
    if n < 2:
        return False

    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            return False
    return True


def reverse_number(n):
    """Return n with its digits reversed, preserving its sign."""
    sign = -1 if n < 0 else 1
    reversed_digits = int(str(abs(n))[::-1])
    return sign * reversed_digits

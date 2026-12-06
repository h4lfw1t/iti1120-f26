def digit_sum(n: int) -> int:
    """
    Returns the sum of the digits of n, assuming n is a non-negative integer.

    :param n: The integer whose digits are to be summed.
    :type n: int
    :return: The sum of the digits of n.
    :rtype: int
    """
    # Base case: if n is 0, return 0
    # Recursive case: return the last digit (n % 10) plus the sum of the digits of n // 10
    return digit_sum(n // 10) + n % 10 if n > 0 else 0


def digital_root(n: int) -> int:
    """
    Returns the digital root of n, assuming n is a non-negative integer.

    :param n: The integer whose digital root is to be calculated.
    :type n: int
    :return: The digital root of n.
    :rtype: int
    """
    # Base case: if n is a single-digit number, return n
    # Recursive case: calculate the digital root of the sum of the digits of n
    return n if n < 10 else digital_root(digit_sum(n))
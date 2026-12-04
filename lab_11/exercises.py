# Exercise 1

def m(i: int) -> float:
    """
    Computes the sum of the series 1/3 + 2/5 + 3/7 + ... + i/(2*i + 1) using recursion.

    :param i: The number of terms in the series.
    :return: The sum of the series.
    """
    if i == 1:
        return 1 / 3
    else:
        return (i / (2 * i + 1)) + m(i - 1)

for test_case in range(1, 11):
    print(f"m({test_case}) = {m(test_case)}")


# Exercise 2

def count_digits(n: int) -> int:
    """
    Counts the number of digits in a positive integer n using recursion.

    :param n: The positive integer whose digits are to be counted.
    :return: The number of digits in n.
    """
    if n < 10:
        return 1
    else:
        return 1 + count_digits(n // 10)

for test_case in range(1, 11):
    print(f"count_digits(10^{test_case}) = {count_digits(10 ** test_case)}")


# Exercise 3

def is_palindrome(s: str) -> bool:
    """
    Checks if a string s is a palindrome using recursion.

    :param s: The string to be checked.
    :return: True if s is a palindrome, False otherwise.
    """
    if len(s) <= 1:
        return True
    else:
        return s[0].lower() == s[-1].lower() and is_palindrome(s[1:-1])

is_palindrome_test_cases = ["blurb", "a", "anna", "Anna", "A man, a plan, a canal -- Panama!", "Madam, I'm Adam"]

for test_case in is_palindrome_test_cases:
    print(f"is_palindrome(\"{test_case}\") = {is_palindrome(test_case)}")


# Exercise 4

def is_palindrome_v2(s: str) -> bool:
    """
    Checks if a string s is a palindrome using recursion, ignoring non-alphanumeric characters and case.

    :param s: The string to be checked.
    :return: True if s is a palindrome, False otherwise.
    """
    # Remove non-alphanumeric characters and convert to lowercase
    cleaned_s = ''.join(filter(str.isalnum, s)).lower()

    if len(cleaned_s) <= 1:
        return True
    else:
        return cleaned_s[0] == cleaned_s[-1] and is_palindrome_v2(cleaned_s[1:-1])

is_palindrome_v2_test_cases = [
    "A man, a plan, a canal — Panama!",
    "Go hand a salami, I'm a lasagna hog",
    "Madam, I'm Adam",
    "Madam, I'm",
    "blurb",
    "a",
    "Anna"
]

for test_case in is_palindrome_v2_test_cases:
    print(f"is_palindrome_v2(\"{test_case}\") = {is_palindrome_v2(test_case)}")


# Exercise 5

def gcd(a: int, b: int) -> int:
    """
    Computes the greatest common divisor (GCD) of two positive integers a and b using recursion.
    Implementation of Euclid's algorithm.

    :param a: The first positive integer.
    :param b: The second positive integer.
    :return: The GCD of a and b.
    """
    if b == 0:
        return a
    else:
        return gcd(b, a % b)

gcd_test_cases = {
    (24, 36): 12,
    (100, 25): 25,
    (17, 13): 1,
    (1000, 1000): 1000,
    (1, 1): 1
}
for test_case, expected_result in gcd_test_cases.items():
    result = gcd(test_case[0], test_case[1])
    print(f"gcd({test_case[0]}, {test_case[1]}) = {result}, expected: {expected_result}")
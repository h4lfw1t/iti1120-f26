# Task 1

def orange(n):
    if n > 0:
        print(n, end=" ")
        orange(n - 2)

orange(10)

# Output:
# 10 8 6 4 2

def guava(n):
    if n > 0:
        guava(n - 2)
        print(n, end=" ")

guava(10)

# Output:
# 2 4 6 8 10


# Task 2

def mulberry(n: int) -> int:
    """
    Returns the sum of all integers from 1 to n using recursion. Assumes n is a positive integer.

    :param n: The positive integer up to which the sum is calculated.
    :return: The sum of all integers from 1 to n.
    """
    if n == 1:
        return 1
    else:
        return n + mulberry(n - 1)

print(mulberry(4))

# Output:
# 10
# Recursive depth of 1000 calls by default, i.e., mulberry(n) n >= 1000 or n <= 0 will cause a RecursionError.


# Task 3

def cantaloupe(n: int):
    """
    Prints the digits of a positive integer n in reverse order using recursion.

    :param n: The positive integer whose digits are to be printed in reverse order.
    """
    if n > 0:
        print(n % 10)
        cantaloupe(n // 10)

cantaloupe(7254)


# Task 4

def almond(lst: list):
    """
    Returns the maximum element in a list using recursion.

    :param lst: A list of numbers from which the maximum element is to be found.
    :return: The maximum element in the list.
    """
    if len(lst) == 1:
        return lst[0]
    else:
        tmp = almond(lst[0: len(lst) - 1])
        if tmp > lst[len(lst) - 1]:
            return tmp
        else:
            return lst[len(lst) - 1]

a = [2, 7, -11]
print(almond(a))

# Output:
# 7

# Task 5

def fig(lst: list, high: int):
    """
    Returns the maximum element in a list using recursion, given the list and the index of the last element to consider.

    :param lst: A list of numbers from which the maximum element is to be found.
    :param high: The index of the last element to consider in the list.
    :return: The maximum element in the list.
    """
    if high == 0:
        return lst[0]
    else:
        tmp = fig(lst, high - 1)
        if tmp > lst[high]:
            return tmp
        else:
            return lst[high]

a = [2, 7, -11]
print(fig(a, len(a) - 1))

# Output:
# 7


# Task 6

def nox(s: str, ch: str) -> str:
    """
    Removes all occurrences of a specified character from a string using recursion.

    :param s: The string from which the character is to be removed.
    :param ch: The character to be removed from the string.
    :return: A new string with all occurrences of the specified character removed.
    """
    if len(s) == 0:
        return s
    elif s[0] == ch:
        return nox(s[1:], ch)
    else:
        return s[0] + nox(s[1:], ch)

print(nox("Cacic", "c"))

# Output:
# Cai



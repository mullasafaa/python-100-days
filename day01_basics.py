"""Day 1: Python basics and introductory coding problems."""


def print_fizzbuzz(n):
    """Print FizzBuzz for every number from 1 through n."""
    for number in range(1, n + 1):
        if number % 3 == 0 and number % 5 == 0:
            print("FizzBuzz")
        elif number % 3 == 0:
            print("Fizz")
        elif number % 5 == 0:
            print("Buzz")
        else:
            print(number)


def reverse_string(text):
    """Return text in reverse order."""
    reversed_text = ""
    for char in text:
        reversed_text = char + reversed_text
    return reversed_text


def is_valid_palindrome(text):
    """Ignore case and non-alphanumeric characters."""
    cleaned = "".join(char.lower() for char in text if char.isalnum())
    return cleaned == cleaned[::-1]


def two_sum(nums, target):
    """Return indices of two values that add up to target, or []."""
    seen = {}
    for index, number in enumerate(nums):
        complement = target - number
        if complement in seen:
            return [seen[complement], index]
        seen[number] = index
    return []


def count_vowels(text):
    """Count a, e, i, o, u (case-insensitively)."""
    vowels = "aeiou"
    count = 0
    for char in text.lower():
        if char in vowels:
            count += 1
    return count


if __name__ == "__main__":
    print("FizzBuzz:")
    print_fizzbuzz(15)

    print("\nReverse:", reverse_string("python"))
    print("Palindrome:", is_valid_palindrome("A man, a plan, a canal: Panama"))
    print("Two Sum:", two_sum([2, 7, 11, 15], 9))
    print("Vowel count:", count_vowels("Hello Python"))

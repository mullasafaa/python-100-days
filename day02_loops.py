"""Day 2: Control flow, loops, functions, and coding problems."""

import random


def fibonacci(n):
    """Return the first n Fibonacci numbers."""
    if n <= 0:
        return []
    if n == 1:
        return [0]

    numbers = [0, 1]
    a, b = 0, 1

    while len(numbers) < n:
        next_number = a + b
        numbers.append(next_number)
        a, b = b, next_number

    return numbers


def is_prime(n):
    """Return True if n is prime, otherwise False."""
    if n < 2:
        return False

    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            return False

    return True


def find_missing(nums):
    """Find the missing value from distinct numbers in range 0..n."""
    size = len(nums)
    expected_sum = size * (size + 1) // 2
    actual_sum = 0

    for number in nums:
        actual_sum += number

    return expected_sum - actual_sum


def contains_duplicate(nums):
    """Return True if any value occurs more than once."""
    seen = set()

    for number in nums:
        if number in seen:
            return True
        seen.add(number)

    return False


def sum_of_digits(n):
    """Return the sum of the digits of an integer."""
    n = abs(n)
    total = 0

    while n > 0:
        digit = n % 10
        total += digit
        n //= 10

    return total


def play_guessing_game():
    """Play one round of the number guessing game."""
    secret_number = random.randint(1, 100)
    attempts = 0

    print("\nI have selected a number between 1 and 100.")

    while True:
        try:
            guess = int(input("Enter your guess (1-100): "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if not 1 <= guess <= 100:
            print("Please choose a number between 1 and 100.")
            continue

        attempts += 1

        if guess > secret_number:
            print("Too high!")
        elif guess < secret_number:
            print("Too low!")
        else:
            print(f"Correct! You won in {attempts} attempt(s).")
            break


def guessing_game():
    """Allow the player to replay the guessing game."""
    while True:
        play_guessing_game()
        replay = input("Do you want to play again? (yes/no): ").strip().lower()

        if replay != "yes":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    print("Fibonacci:", fibonacci(7))
    print("Prime checks:", is_prime(7), is_prime(9))
    print("Missing number:", find_missing([3, 0, 1]))
    print("Contains duplicate:", contains_duplicate([1, 2, 3, 1]))
    print("Sum of digits:", sum_of_digits(1234))

    # Uncomment to play:
    # guessing_game()

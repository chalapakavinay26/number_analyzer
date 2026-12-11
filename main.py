def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def factorial_value(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def digit_sum(n):
    total = 0
    for ch in str(abs(n)):
        total += int(ch)
    return total


def reverse_number(n):
    sign = -1 if n < 0 else 1
    reversed_digits = int(str(abs(n))[::-1])
    return sign * reversed_digits


def read_int(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("Invalid input! Please enter a valid integer.")


def analyze_number(num):
    parity = "Even" if num % 2 == 0 else "Odd"
    prime_status = "Yes" if is_prime(num) else "No"
    rev_num = reverse_number(num)
    d_sum = digit_sum(num)

    print("\n--- Number Analysis ---")
    print(f"Number          : {num}")
    print(f"Even or Odd     : {parity}")
    print(f"Prime Number    : {prime_status}")
    print(f"Digit Sum       : {d_sum}")
    print(f"Reversed Number : {rev_num}")

    if 0 <= num <= 20:
        print(f"Factorial ({num}!) : {factorial_value(num)}")
    else:
        print("Factorial       : Skipped (enter 0 to 20 for factorial)")


def print_table(num):
    print(f"\n--- Multiplication Table for {num} ---")
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")


def main():
    print("=== Number & Math Analyzer ===")

    while True:
        print("\n1. Analyze an Integer")
        print("2. Print Multiplication Table (1-10)")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            number = read_int("Enter an integer: ")
            analyze_number(number)

        elif choice == "2":
            number = read_int("Enter an integer for table: ")
            print_table(number)

        elif choice == "3":
            print("Exiting Number & Math Analyzer.")
            break

        else:
            print("Invalid choice! Select 1, 2, or 3.")


if __name__ == "__main__":
    main()

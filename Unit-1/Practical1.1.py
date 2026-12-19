# Unit: 1
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite
# Gunjan_Rokade_10537

def get_int(prompt):
    """Read an integer with explicit type casting and validation."""
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Please enter a positive integer.")
                continue
            return value
        except ValueError:
            print("Invalid input! Enter a whole number.")
 
 
def prime_factors_and_check():
    n = get_int("Enter a number: ")
    is_prime = n > 1
    i = 2
    while i * i <= n:
        if n % i == 0:
            is_prime = False
            break
        i += 1
    print(f"{n} is {'a prime' if is_prime else 'not a prime'} number.")
 
    factors, temp, f = [], n, 2
    while temp > 1:
        if temp % f == 0:
            factors.append(f)
            temp //= f
        else:
            f += 1
    print("Prime factors:", factors if n > 1 else "None")
 
 
def armstrong_palindrome():
    n = get_int("Enter a number: ")
    digits = str(n)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    print(f"{n} is {'an' if total == n else 'not an'} Armstrong number.")
    print(f"{n} is {'a' if digits == digits[::-1] else 'not a'} Palindrome.")
 
 
def gcd_lcm():
    a = get_int("Enter first number: ")
    b = get_int("Enter second number: ")
    x, y = a, b
    while y:
        x, y = y, x % y
    print(f"GCD = {x}")
    print(f"LCM = {(a * b) // x}")
 
 
def pyramid():
    rows = get_int("Enter number of rows: ")
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()
 
 
def future_option():
    pass  # placeholder for a future option
 
 
while True:
    print("\n===== NUMBER THEORY & PATTERN SUITE =====")
    print("1. Prime factors & prime check")
    print("2. Armstrong & Palindrome")
    print("3. GCD / LCM")
    print("4. Numeric pyramid")
    print("5. Future option (coming soon)")
    print("6. Exit")
    choice = input("Enter your choice (1-6): ")
 
    if choice == "1":
        prime_factors_and_check()
    elif choice == "2":
        armstrong_palindrome()
    elif choice == "3":
        gcd_lcm()
    elif choice == "4":
        pyramid()
    elif choice == "5":
        future_option()
        print("Feature coming soon!")
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice! Try again.")
        continue

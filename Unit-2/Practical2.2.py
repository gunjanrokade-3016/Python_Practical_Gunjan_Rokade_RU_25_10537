# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit
#Gunjan_Rokade_10537

operations = 0      # global counter of operations executed
 
 
def track():
    global operations
    operations += 1
 
 
# ---------- (a) Recursion ----------
def fibonacci(n):
    track()
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)
 
 
def factorial(n):
    track()
    return 1 if n <= 1 else n * factorial(n - 1)
 
 
def list_sum(lst):
    track()
    return 0 if not lst else lst[0] + list_sum(lst[1:])
 
 
def binary_search(lst, target, low, high):
    track()
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)
 
 
# ---------- (b) Arguments & scope ----------
def greet(name, greeting="Hello", punctuation="!"):
    track()
    local_msg = f"{greeting}, {name}{punctuation}"     # local variable
    return local_msg
 
 
# ---------- (c) Pipeline ----------
def pipeline(data):
    track()
    cleaned = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * 0.9, 2), cleaned))   # 10% off
    squared = list(map(lambda x: x ** 2, evens))
    return cleaned, evens, discounted, squared
 
 
while True:
    print("\n1. Recursion toolkit  2. Arguments & scope  3. Data pipeline  4. Exit")
    ch = input("Choice: ")
    if ch == "1":
        n = int(input("Enter n (for Fibonacci/Factorial): "))
        print("Fibonacci series:", [fibonacci(i) for i in range(n)])
        print(f"{n}! =", factorial(n))
        nums = list(map(int, input("Enter numbers separated by space: ").split()))
        print("Recursive sum:", list_sum(nums))
        nums.sort()
        t = int(input("Search target: "))
        idx = binary_search(nums, t, 0, len(nums) - 1)
        print("Sorted list:", nums)
        print("Found at index", idx if idx != -1 else "- not found")
    elif ch == "2":
        print(greet("Amit"))
        print(greet("Amit", "Welcome"))
        print(greet(punctuation="...", name="Riya", greeting="Hi"))
    elif ch == "3":
        data = list(map(float, input("Enter numbers (incl. negatives): ").split()))
        cleaned, evens, disc, sq = pipeline(data)
        print("Without negatives :", cleaned)
        print("Even numbers      :", evens)
        print("10% discounted    :", disc)
        print("Squares of evens  :", sq)
    elif ch == "4":
        print("Total operations executed:", operations)
        break
    else:
        print("Invalid choice.")

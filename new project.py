summary = {}
def input_data():
    """Takes a 1D list, 2D list, or sample data."""
    print("1. 1D List  2. 2D List  3. Sample 1D")
    ch = input("Choice: ")
    if ch == "1":
        raw = input("Enter numbers (space separated): ")
        return [int(x) for x in raw.split()], "1D"
    elif ch == "2":
        rows = int(input("Number of rows: "))
        grid = []
        for i in range(rows):
            raw = input(f"Row {i+1} numbers: ")
            grid.append([int(x) for x in raw.split()])
        return grid, "2D"
    else:
        data = [34, 12, 56, 78, 43, 21, 90, 12]
        print("Sample data:", data)
        return data, "1D"
def to_1d(data, kind):
    """Converts a 2D list to 1D for easy math."""
    if kind == "1D":
        return data
    flat = []
    for row in data:
        flat.extend(row)
    return flat
def show_summary(nums):
    """Uses built-in functions, UDF, global, *args, and **kwargs."""
    global summary
    avg = round(sum(nums) / len(nums), 2)
    summary = {
        "Count": len(nums),
        "Min": min(nums),
        "Max": max(nums),
        "Sum": sum(nums),
        "Average": avg
    }
    print("\n--- Summary (**kwargs) ---")
    print_kwargs(**summary)
    print("Unique values:", list(set(nums)))
    dups = list(set([x for x in nums if nums.count(x) > 1]))
    print("Duplicates:", dups)
def print_kwargs(**kwargs):
    """Prints key-value pairs using **kwargs."""
    for k, v in kwargs.items():
        print(f"{k}: {v}")
def show_args(*args):
    """Prints multiple values using *args."""
    print("Values (*args):", args)
def factorial(n):
    """Calculates factorial using recursion."""
    if n <= 1:
        return 1
    return n * factorial(n - 1)
def get_stats(nums):
    """Returns multiple statistics at once."""
    return min(nums), max(nums), sum(nums), round(sum(nums) / len(nums), 2)
data = []
kind = "1D"
while True:
    print("\n--- Main Menu ---")
    print("1. Input Data")
    print("2. Display Summary (Built-in, global, **kwargs)")
    print("3. Factorial (Recursion)")
    print("4. Filter & Square (Lambda, filter, map)")
    print("5. Sort Data (sort & sorted)")
    print("6. Multiple Return Values")
    print("7. Show __doc__ & *args")
    print("8. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        data, kind = input_data()
    elif choice == "2":
        if not data:
            print("Enter data first!")
        else:
            show_summary(to_1d(data, kind))
    elif choice == "3":
        n = int(input("Enter number: "))
        print("Factorial:", factorial(n))
    elif choice == "4":
        if not data:
            print("Enter data first!")
        else:
            nums = to_1d(data, kind)
            t = int(input("Enter threshold: "))
            filtered = list(filter(lambda x: x >= t, nums))
            squared = list(map(lambda x: x * x, filtered))
            print("Filtered (>= threshold):", filtered)
            print("Squared (map):", squared)
    elif choice == "5":
        if not data:
            print("Enter data first!")
        elif kind == "1D":
            order = input("1. Ascending  2. Descending: ")
            data.sort(reverse=(order == "2"))
            print("Sorted in-place (sort):", data)
        else:
            new_grid = [sorted(row) for row in data]
            print("Original 2D:", data)
            print("New Sorted Rows (sorted):", new_grid)
    elif choice == "6":
        if not data:
            print("Enter data first!")
        else:
            mn, mx, sm, av = get_stats(to_1d(data, kind))
            print(f"Min: {mn}, Max: {mx}, Sum: {sm}, Avg: {av}")
    elif choice == "7":
        print("\n--- Docstrings (__doc__) ---")
        for f in [input_data, show_summary, factorial, get_stats]:
            print(f"{f.__name__}: {f.__doc__}")
        show_args(*to_1d(data, kind))
    elif choice == "8":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
print("Simple Calculator")
print("1. Addition")
print("2. Subtraction")

choice = input("Enter your choice: ")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if choice == "1":
    from addition import add
    print("Result:", add(a, b))
elif choice == "2":
    from subtraction import subtract
    print("Result:", subtract(a, b))
else:
    print("Invalid choice")

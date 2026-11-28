
# Simple Calculator in Python

print("==============================")
print("       SIMPLE CALCULATOR")
print("==============================")

# Take input from user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Display operations
print("\nSelect Operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

# Take operation choice
choice = input("\nEnter your choice (1-4): ")

# Perform calculation
if choice == "1":
    result = num1 + num2
    print("\nResult:", result)

elif choice == "2":
    result = num1 - num2
    print("\nResult:", result)

elif choice == "3":
    result = num1 * num2
    print("\nResult:", result)

elif choice == "4":
    if num2 != 0:
        result = num1 / num2
        print("\nResult:", result)
    else:
        print("\nError: Cannot divide by zero!")

else:
    print("\nInvalid choice! Please select 1-4.")

print("\nThank you for using Simple Calculator!")

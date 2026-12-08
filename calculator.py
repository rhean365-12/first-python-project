while True:
    print("===== MY FIRST CALCULATOR =====")
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    print("\nChoose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")
    choice = input("Enter your choice (1-4): ")
    if choice == "1":
        result = num1 + num2
        print("Result:", result)
    elif choice == "2":
        result = num1 - num2
        print("Result:", result)
    elif choice == "3":
        result = num1 * num2
        print("Result:", result)
    elif choice == "4":
        if num2 != 0:
            result = num1 / num2
            print("Result:", result)
        else:
            print("Error: Cannot divide by zero!")
    elif choice == "5":
        print("Exited")
        break
    else:
        print("Invalid choice!")
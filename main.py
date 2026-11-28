print("Hello World!")
print("سلام! من برنامه نویسی پایتون را شروع کردم.")
print("این اولین برنامه من در GitHub است.")
print("Welcome to Python!")

name = input("What is your name? ")

age = input("How old are you? ")

print("Hello", name)
print("Your age is", age)
print("Welcome to programming!")
num1 = int(input("Enter first number: "))

num2 = int(input("Enter second number: "))

result = num1 + num2

print("The result is:", result)
num1 = int(input("Enter first number: "))

num2 = int(input("Enter second number: "))

print("Addition:", num1 + num2)

print("Subtraction:", num1 - num2)

print("Multiplication:", num1 * num2)

print("Division:", num1 / num2)
age = int(input("How old are you? "))

if age >= 18:

    print("You are an adult.")

else:

    print("You are under 18.")
    
    num1 = float(input("Enter first number: "))

num2 = float(input("Enter second number: "))

print("1. Addition")

print("2. Subtraction")

print("3. Multiplication")

print("4. Division")

choice = input("Choose an operation (1-4): ")

if choice == "1":

    print("Result:", num1 + num2)

elif choice == "2":

    print("Result:", num1 - num2)

elif choice == "3":

    print("Result:", num1 * num2)

elif choice == "4":

    if num2 != 0:

        print("Result:", num1 / num2)

    else:

        print("Cannot divide by zero!")

else:

    print("Invalid choice!")
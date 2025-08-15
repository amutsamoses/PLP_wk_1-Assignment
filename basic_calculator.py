num1 = float(input("Enter your First Number: "))
num2 = float(input("Enter your Second Number: "))

operator = input("Select your Math Operation (+, -, *. /): ")

if operator == "+":
    result = num1 + num2
    print(f"The Addition of {num1} + {num2} is: {result}")
    
if operator == "-":
    result = num1 - num2
    print(f"The Subtraction of {num1} - {num2} is: {result}")
    
if operator == "*":
    result = num1 * num2
    print(f"The Multiplication of {num1} * {num2} is: {result}")
    
if operator == "/":
    result = num1 / num2
    print(f"The Division of {num1} / {num2} is: {result}")

print("Thank you for using the basic calculator!")
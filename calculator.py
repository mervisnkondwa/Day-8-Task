# calculator.py
# Ask for two numbers
num1 = float(input("Enter first number: "))
op = input("Enter an operator (+, -, *, /, %, **): ")
num2 = float(input("Enter second number: "))

if op == "+":
    result = num1 + num2
elif op == "-":
    result = num1 - num2
elif op == "*":
    result = num1 * num2
elif op == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error! Division by zero."
elif op == "%":
    result = num1 % num2
elif op == "**":
    result = num1 ** num2
else:
    result = "Invalid operator."
print(f"\nResult: {result}")

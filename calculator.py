class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        return a / b


c1 = Calculator()

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Addition =", c1.add(num1, num2))
print("Subtraction =", c1.subtract(num1, num2))
print("Multiplication =", c1.multiply(num1, num2))

if num2 != 0:
    print("Division =", c1.divide(num1, num2))
else:
    print("Cannot divide by zero")
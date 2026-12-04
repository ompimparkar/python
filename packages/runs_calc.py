num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
from maths_oops.basic.add import addition
from maths_oops.basic.sub import subtraction
from maths_oops.advance.div import division
from maths_oops.advance.mul import multiplication
print("addition is ",addition(num1,num2))
print("subtraction is ",subtraction(num1,num2))
print("division is ",division(num1,num2))
print("multiplication is ",multiplication(num1,num2))


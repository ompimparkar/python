# print("hello world ") 

# # check whetther a or b is greater 
# a=10
# b=20
# if (a>b):
#     print("a is bigger ")
# else:
#     print("b is bigger ")

# #eligible for vote or not 
# age=int(input(("enter the age")))
# criteria_age=18
# if age>=criteria_age :
#     print("yes eligible")
# else:
#     print("not eligible")

# min_amt = 5000
# balance = 8000
# withdraw_amt = int(input("Enter the amount: "))

# if withdraw_amt >= min_amt:
#     if withdraw_amt <= balance:
#         balance = balance - withdraw_amt
#         print("Withdrawal successful!")
#         print("Remaining balance:", balance)
#     else:
#         print("Insufficient balance!")
# else:
#     print("Minimum withdrawal amount is 5000.")

# addition problem 

# a = 10
# b = 20
# print("1.Addition")
# print("2.subtraction")
# print("3.divison")
# print("4.multipication")

# choose = int(input("Enter your choice: "))
# if choose == 1:
#     print("Addition:", a + b)
# elif choose == 2:
#     print("Subtraction:", a - b)
# elif choose == 3:
#     print("Division:", a / b)
# else:
#     print("Multiplication:", a * b)


# balance = 10000
# isrunning = True

# while isrunning:
#     print("\n***** BANKING MENU *****")
#     print("1. Deposit")
#     print("2. Withdraw")
#     print("3. Check Balance")
#     print("4. Exit")

#     choice = int(input("Enter your choice: "))

#     if choice == 1:
#         dep = int(input("Enter deposit amount: "))
#         balance = balance + dep
#         print("Your new balance is:", balance)

#     elif choice == 2:
#         withdraw = int(input("Enter withdrawal amount: "))

#         if withdraw > balance:
#             print("Insufficient balance!")
#         else:
#             balance = balance - withdraw
#             print("Your new balance is:", balance)

#     elif choice == 3:
#         print("Your balance is:", balance)

#     elif choice == 4:
#         print("Thank you for using our banking system!")
#         isrunning = False

#     else:
#         print("Invalid choice! Please try again.")





# Balance=100000

# def deposite(Balance):
#     dep=int(input("Enter amount to deposit:"))
#     Balance=Balance+dep
#     print(f"Balance is {Balance}")

# def withdraw(Balance):
#     withdraw=int(input("Enter amount to withdraw: "))
#     Balance=Balance-withdraw
#     print(f"Balance is {Balance}")

# def check(balance):
#     print(f"Your Current Balance is {Balance}")  

# def EXIT(Balance):
#     isrunning=True
#     print("Thankyou for using our banking system") 

# isrunning=False
# while not isrunning:
#     print("*****Menu*****")
#     print("1. DEPOSIT")
#     print("2. WITHDRAW")
#     print("3. CHECK BALANCE")
#     print("4. EXIT")

#     choice = int(input("Enter the menu choice: "))

# if choice == 1:
#     print("Deposit")

# elif choice == 2:
#     print("Withdraw")

# elif choice == 3:
#     print("Check Balance")

# elif choice == 4:
#     print("Exit")

# else:
#     print("Invalid choice, Please try again!!")

# try:
#     num=int(input("enter any number"))
#     result=100/num
#     print(" result=",result)
# except ZeroDivisionError:
#     print("dont enter 0 , it will give error ")
# except ValueError:
#     print("please enter numeric value")
# except NameError:
#     print("variable is not declared.")
# finally:
#     print("in finally block")



# # Question 1: Write a Python program to print numbers from 1 to 10 using a for loop.

# for i in range(1, 11):
#     print(i)


# # Question 2: Write a Python program to print numbers from 1 to the number entered by the user.

# n = int(input("Enter a number: "))

# for i in range(1, n + 1):
#     print(i)


# # Question 3: Write a Python program to print all even numbers from 1 to the user-entered number.

# n = int(input("Enter a number: "))

# for i in range(1, n + 1):
#     if i % 2 == 0:
#         print(i)


# # Question 4: Write a Python program to print all odd numbers from 1 to the user-entered number.

# n = int(input("Enter a number: "))

# for i in range(1, n + 1):
#     if i % 2 != 0:
#         print(i)


# # Question 5: Write a Python program to calculate the sum of numbers from 1 to 10 using a for loop.

# total = 0

# for i in range(1, 11):
#     total = total + i

# print("Total:", total)


# # Question 6: Write a Python program to print the multiplication table of a number entered by the user.

# n = int(input("Enter a number: "))

# for i in range(1, 11):
#     print(n, "x", i, "=", n * i)


# # Question 7: Write a Python program to find the factorial of a number entered by the user.

# n = int(input("Enter a number: "))
# fact = 1

# for i in range(1, n + 1):
#     fact = fact * i

# print("Factorial:", fact)


# # Question 8: Write a Python program to calculate the sum of all even numbers from 1 to the user-entered number.

# n = int(input("Enter a number: "))
# total = 0

# for i in range(1, n + 1):
#     if i % 2 == 0:
#         total = total + i

# print("Sum of even numbers:", total)


# # Question 9: Write a Python program to count how many numbers are divisible by 5 from 1 to the user-entered number.

# n = int(input("Enter a number: "))
# count = 0

# for i in range(1, n + 1):
#     if i % 5 == 0:
#         count = count + 1

# print("Count:", count)


# # Question 10: Write a Python program to reverse a number entered by the user using a for loop.

# n = int(input("Enter a number: "))
# rev = 0

# for i in range(len(str(n))):
#     digit = n % 10
#     rev = rev * 10 + digit
#     n = n // 10

# print("Reverse:", rev)


# # Question 11: Write a Python program to calculate the sum of all digits of a number entered by the user.

# n = int(input("Enter a number: "))
# total = 0

# for i in range(len(str(n))):
#     digit = n % 10
#     total = total + digit
#     n = n // 10

# print("Sum of digits:", total)


# # Question 12: Write a Python program to check whether a number entered by the user is a prime number or not.

# n = int(input("Enter a number: "))
# count = 0

# for i in range(1, n + 1):
#     if n % i == 0:
#         count = count + 1

# if count == 2:
#     print("Prime Number")
# else:
#     print("Not Prime Number")



# list
# student = ["arya", "atharv", "om"]
# student[2] = "mihir"
# print("Updated Student List:", student)
# print("Third Student:", student[2])
# print("\nStudent List with Index:")
# student.append("omm")
# student.remove("omm")
# del student[0]
# for index, x in enumerate(student, start=1):
#     print(f"{index}. {x}")


# student_list = ["John", "Neha", "Rahul"]

# print(student_list)

# print("Before adding Ram")
# print(student_list)

# print("After adding Ram")
# student_list.append("Ram")
# print(student_list)

# print("Removed Neha")
# student_list.remove("Neha")
# print(student_list)

# print("Removed John")
# del student_list[0]
# print(student_list)

# print("Final Student List")

# for student in student_list:
#     print(student)

# student_dict={
#     "roll.no":12,
#     "name":"ram",
#     "std":9,
#     "marks":90
# }
# print(student_dict)

# student_dict = {
#     "roll_number": 101,
#     "name": "Aryan",
#     "std": 9,
#     "marks": 85
# }

# print(student_dict)
# #Accessing values using keys
# roll_number = student_dict["roll_number"]
# print("Roll Number:", roll_number)

# roll_number_get = student_dict.get("roll_number")#using get() method to access value
# print("Roll Number using get():", roll_number_get)

# student_dict["school"]="sarawati"
# print(student_dict)

# allkeys=student_dict.keys()
# print(allkeys)

# allvalues=student_dict.values()
# print(allvalues)





# # Q1. Create a new dictionary

# employees = {
#     "emp_id": 101,
#     "emp_name": "Rahul",
#     "emp_age": 25,
#     "emp_salary": 50000,
#     "emp_department": "IT",
#     "emp_city": "Mumbai"
# }

# # Q2. Add new key value pair

# employees["emp_joining"] = 2025

# # Q3. Print employee data

# print("Employee Data")
# print(employees)

# # Q4. Print all keys

# print("All Keys")
# print(employees.keys())

# # Q5. Print all values

# print("All Values")
# print(employees.values())

# # Q6. Print keys one by one

# print("Keys One by One")
# for key in employees:
#     print(key)

# # Q7. Print values one by one

# print("Values One by One")
# for value in employees.values():
#     print(value)


# num=int(input("enter any number"))
# print("multiplication table of",num)
# for i in range(1,11):
#     print(num,"*",i,"=",num*i)

# finding greatest number among three numbers
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))
# if a > b and a > c:
#     print(a, "is greatest")
# elif b > a and b > c:
#     print(b, "is greatest")
# else:
#     print(c, "is greatest")


# text="Hello World"
# vowels = "aeiou"
# count = 0
# list = []

# for i in text.lower():
#     if i in vowels :
#         count+=1
#         list.append(i)
#         print(f"There are {count} vowels in the string.")
#         print(f"Vowels found: {list}")



# num_list=[9,10,34,55,45,100,23,43]
# list=[]
# for i in num_list:
#     if i % 5==0:
#         list.append(i)
#         print("number are",list)


# write code for leap year 
# year=int(input("enter the year"))
# if (year % 400 == 0):
#     print("leap year")
# elif (year % 100==0):
#     print("not leap year")
# elif (year % 4 == 0):
#     print("yes leap year")
# else:
#     print("not leap year")


# for i in range(1, 6):
#     for j in range(i):
#         print(j, end=" ")
#     print("\n")


# reverse the digit of number

# num = input("Enter a number: ")
# reverse = num[::-1]
# print( reverse)

# num=123
# rev_num=0
# while num>0:
#     digit=num%10
#     rev_num=rev_num*10+digit
#     num=num//10
#     print("rev no =",rev_num)



# num=int(input("enter any number"))
# count=num
# sum=0
# while count>0:
#     sum=sum+count
#     count=count-1   
#     print(sum)



# find the largest from the list 
# list=[1,2,3]
# largest=list[0]
# for i in list:
#     if i>largest:
#         largest=i
# print("largest number is",largest)


# find the smallest from the list 
# list=[1,2,3]
# smallest=list[0]
# for i in list:
#     if i<smallest:
#         smallest=i
# print("smallest number is",smallest)


# list=[1,2,34,46,23]
# even=[]
# odd=[]
# count=0
# for i in list:
#     if i%2==0:
#         even.append(i)
#     else:
#         odd.append(i)
#         count=count+1       
# print("Even numbers are:", even)
# print("Odd numbers are:", odd)
# print(count)


# area of circle 
# radius =int(input("enter the radius of the circle "))
# def area(radius):
#     A=3.14*radius*radius 
#     print(f"area of the circle with radius {radius} is {A}")
# area(radius)



# principle=int(input("enter the principle amount"))
# time=float(input("enter the time in years"))
# def interest(principle,time,rate=0.7):
#     print(f"simple interest is {principle} is {(principle*time*rate)/100}")
# interest(principle,time)
# simple_interest=interest(principle,time)

# create dictionary 
world={
    "india":"delhi",
    "japan":"tokyo",
    "france":"paris",
}
print("----countries----")
for keys in  world.keys():
    print(keys)

print("----capitals----")
for key in world.keys():
    print(world[key])

def Getcapitals(world,country):
    capital = world.get(country)
    print(capital)
Getcapitals(world,"india")
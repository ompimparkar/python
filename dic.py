student = {
    "Name": "Rahul",
    "Age": 20,
    "Branch": "Computer Engineering"
}

# Display complete dictionary
print(student)

# Display student's age
print("Student Age:", student["Age"])


products = {
    "Laptop": 50000,
    "Mouse": 500,
    "Keyboard": 1000
}

# Display Mouse price
print("Mouse Price:", products["Mouse"])

# Update Keyboard price
products["Keyboard"] = 1200

# Display updated dictionary
print(products)


def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "F"

marks = int(input("Enter your marks: "))

grade = calculate_grade(marks)

print("Your Grade:", grade)



def reverse_number(num):
    reverse = 0

    while num > 0:
        digit = num % 10
        reverse = reverse * 10 + digit
        num = num // 10

    return reverse

num = int(input("Enter a number: "))

print("Reversed Number:", reverse_number(num))
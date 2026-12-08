import sys, os

# import modules
# print(modules.greet("Moinul"))
# print("Addition:", modules.add(20, 10))
# print("Subtraction:", modules.subtract(20, 10))
# print("Multiplication:", modules.multiply(20, 10))
# print("Division:", modules.divide(20, 10))
# print("Square:", modules.calculate_square(5))
# print(modules.get_user_info("Moinul", 26, "Dhaka"))

# import modules as m
# print(m.greet("Moinul"))
# print("Addition:", m.add(20, 10))
# print("Subtraction:", m.subtract(20, 10))
# print("Multiplication:", m.multiply(20, 10))
# print("Division:", m.divide(20, 10))
# print("Square:", m.calculate_square(5))
# print(m.get_user_info("Moinul", 26, "Dhaka"))


# from modules import get_user_info, divide, calculate_square
# print("Division:", divide(20, 10))
# print("Square:", calculate_square(5))
# print(get_user_info("Moinul", 26, "Dhaka"))


from modules import Student, Calculator
# student1 = Student("Moinul", 26, "Computer Science")
# print(student1.introduce())
# print(student1.get_department())

calculator = Calculator()
# print("Addition:", calculator.add(20, 10))
# print("Subtraction:", calculator.subtract(20, 10))
# print("Multiplication:", calculator.multiply(20, 10))
# print("Division:", calculator.divide(20, 10))


#command Line Arguments

# num1 = float(sys.argv[1])
# operator = sys.argv[2]
# num2 = float(sys.argv[3])

# if operator == "add":
#     output = calculator.add(num1, num2)
# elif operator == "sub":
#     output = calculator.subtract(num1, num2)
# elif operator == "mul":
#     output = calculator.multiply(num1, num2)
# elif operator == "div":
#     output = calculator.divide(num1, num2)
# else:
#     output = "Invalid number. Something wrong"

# print(output)




# Environment variables
user = os.getenv("USER")
password = os.getenv("password")
print(password)

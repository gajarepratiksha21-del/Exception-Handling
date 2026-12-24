#1
# try:
#     num1=float(input("Enter the first number:"))
#     num2=float(input("Enter the second number:"))
#     result=num1/num2
# except ZeroDivisionError as e:
#     print("Plzz enter Second number grater then zero")
# else:
#     print(result)

#2
# try:
#     n=int(input("Enter the number:"))
# except ValueError as e: 
#     print("Enter the valid input")
# else:
#     print(n)

#3
# try:
#     l1=eval(input("Enter the list: "))
#     print(l1[10])
# except Exception as e:
#     print("Index out of range plzz enter valid index")
# else:
#     print("End of program")

#4
# student_info={"Name":"PRATIKSHA","age":20,"course":"Python"}
# try:
#     k=input("Enter the key:")
#     print(student_info[k])
# except KeyError as k:
#     print("Key does not exist")

#5
# a="PRATIKSHA"
# try:
#     print(b)
  
# except NameError as n:
#     print("The variable is not present")


# 6
# n=int(input("Enter the number:"))
# s=input("Enter the string:")
# try:
#     print(f"Addition :{n+s}")
# except TypeError as t:
#     print("Number and String can not perform addition")

# 7
# v=eval(input("Enter the numbers:"))
# try:
#     if type(v)==list:
#         print(v)
#     else:
#         raise Exception
# except Exception as e:
#     print("Value cannot be convertedas excepted")

# Task 8: Tuple Indexing Create a tuple containing five elements. 
# Accept an index from the user and display the corresponding element. Handle invalid index values
# try:
#     t=(1,2,3,4,5)
#     i=int(input("Enter the index number:"))
#     print(t[i])
# except Exception as e:
#     print("Invalid index value")

# 9. Accept a string from the user and convert it into a float. Handle ValueError if the string contains invalid numeric data
# try:
#     a=float(input("Enter the string:"))
#     print(a)
# except  ValueError as v:
#     print("The string contains invalid numeric data")

# Task 10: List Division Accept a list of numbers and divide each element by a user-entered number. Handle division by zero
# try:
#     l1=eval(input("Enter the list:"))
#     num=float(input("Enter the number:"))
#     for n in l1:
#         result=n/num
#         print(result)
# except ZeroDivisionError as e:
#     print("devision number can not be zero")

# Task 11: Multiple Exceptions Accept two values from the user and perform division
# . Handle ValueError, ZeroDivisionError, and TypeError
# try:
#     num1 = float(input("Enter the first number: "))
#     num2 = float(input("Enter the second number: "))

#     result = num1 / num2
#     print("Division:", result)

# except ValueError:
#     print("Please enter valid numeric values.")

# except ZeroDivisionError:
#     print("Cannot divide by zero.")

# except TypeError:
#     print("Invalid data type.")

# Task 12: Input Validation Accept the user's age. If the entered age is not a valid integer, handle the exception.
# If the age is less than 18, raise an exception
# try:
#     age=int(input("Enter the age:"))
#     if age<18:
#         raise Exception("Age must be 18 or above.")
#     else:
#         print("Valid age")
# except ValueError:
#     print("Please enter a valid integer")

# except Exception as e:
#     print(e)


# 13.Accept a number from the user. Raise an exception if the number is negative. Otherwise, calculate its square root
# import math
# try:
#     num = float(input("Enter a number: "))

#     if num < 0:
#         raise Exception("Negative numbers are not allowed.")

#     result = math.sqrt(num)
#     print("Square root:", result)

# except ValueError:
#     print("Please enter a valid number.")
# except Exception as e:
#     print(e)

# 14.Accept a password from the user. Raise an exception if the password contains fewer than eight characters
# try:
#     password = input("Enter the password: ")

#     if len(password) < 8:
#         raise Exception("Password must contain at least 8 characters.")

#     print("Valid password.")

# except Exception as e:
#     print(e)

# Task 15: Marks Validation Accept student marks from the user. Raise an exception if marks are less than 0 or greater than 100. 
# Handle the exception and display an appropriate message
# try:
#     marks = float(input("Enter student marks: "))

#     if marks < 0 or marks > 100:
#         raise Exception("Marks must be between 0 and 100.")

#     print("Valid marks:", marks)

# except ValueError:
#     print("Please enter valid numeric marks.")

# except Exception as e:
#     print(e)

# Section 2: List, Tuple, Dictionary & String Errors – 15 Tasks
# 16.Create a list of 10 integers. Accept an index from the user and display the element. Handle invalid indexes
# try:
#     l1 = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

#     index = int(input("Enter the index: "))

#     print("Element:", l1[index])

# except ValueError:
#     print("Please enter a valid integer index.")

# except IndexError:
#     print("Invalid index! Please enter an index between 0 and 9.")

# 17.Accept a list of names and a name to remove. Handle ValueError if the entered name is not present in the list
# try:
#     names = ["Pratiksha", "Radhika", "Prajkta", "Vrushali", "Priyanka"]

#     name = input("Enter the name to remove: ")

#     names.remove(name)

#     print("Updated list:", names)

# except ValueError:
#     print("Name is not present in the list.")

# 18.Create a list of integers. Accept a divisor and divide every element by it. Handle division by zero
# try:
#     l1 = [10, 20, 30, 40, 50]
#     num = int(input("Enter the divisor: "))
#     for n in l1:
#         result = n / num
#         print(result)

# except ZeroDivisionError:
#     print("Division by zero is not allowed.")

# except ValueError:
#     print("Please enter a valid integer.")

# 19.Accept five values from the user and convert them into integers. Handle invalid inputs using exception handling
# l1 = []
# for i in range(5):
#     try:
#         num = int(input("Enter a value: "))
#         l1.append(num)

#     except ValueError:
#         print("Please enter a valid integer.")

# print("Integer list:", l1)

# 20.Accept two lists from the user.Attempt to add elements at corresponding indexes.
# Handle IndexError if the lists have different lengths'
# try:
#     l1 = eval(input("Enter the first list: "))
#     l2 = eval(input("Enter the second list: "))

#     for i in range(len(l1)):
#         result = l1[i] + l2[i]
#         print(result)

# except IndexError:
#     print("Both lists must have the same length.")


# Task 21: 
# Tuple Index Access Create a tuple of employee details.
# Accept an index and display the corresponding value. Handle IndexError
# try:
#     emp_details=(1,"Pratiksha","Nashik",30000)
#     index=int(input("Enter the index number: "))
#     print(emp_details[index])
# except IndexError as e:
#     print("Enter valid index number")
# except ValueError as v:
#     print("Enter the integer index number")


# 22.Create a dictionary containing product details. 
# Accept a product key from the user and display its value. Handle KeyError
# try:
#     product_details={"Name":"Laptop","Category":"Electronic","Price":750000}
#     k=input("Enter the key:")
#     print(product_details[k])
# except KeyError as k:
#     print("Key is invalid")

# Task 23: Dictionary Integer Conversion Create a dictionary containing student marks.
# Accept a key and convert its value into an integer. Handle KeyError and ValueError
# try:
#     student={"Python":95,"Java":90,"SQL":85,"HTML":"abc"}
#     key = input("Enter the subject name:")
#     marks = int(student[key])
#     print("Marks:", marks)
# except KeyError as k:
#     print("Enter valid key")
# except ValueError as v:
#     print("Invalid value")


# Task 24: String Index Error Accept a string from the user and access a character using a user-entered index. Handle IndexError
# try:
#     s=input("Enter the string:")
#     i=int(input("Enter the index number:"))
#     print("Charactor of string is:",s[i])
# except IndexError as e:
#     print("Enter valid index number")
# except ValueError as v:
#     print("Enter index in integer")

# # Task 25: String to Integer Division Accept a string containing a number and a divisor.
# # Convert the string into an integer and perform division. Handle ValueError and ZeroDivisionError
# try:
#     num = input("Enter a number:")
#     divisor = int(input("Enter the divisor:"))
#     num = int(num)
#     result = num / divisor

# except ValueError:
#     print("Please enter a valid integer")
# except ZeroDivisionError:
#     print("Division by zero is not allowed")

# else:
#     print("Result:", result)

# # Task 26: List Iteration Create a list of five elements and use an iterator to display all elements.
# # Handle StopIteration when the iterator is exhausted
# try:
#     l1 = [10, 20, 30, 40, 50]
#     i=iter(l1)
#     for num in range(len(l1)):
#         print(next(i))
    

# except StopIteration:
#     print("Iterator is exhausted")

# Task 27: Dictionary Key Validation Accept a dictionary and a key from the user.
# Display the value if the key exists. Handle the exception if the key is unavailable
# try:
#     student={"Name":"PRATIKSHA","Address":"Nashik","Course":"Python"}
#     k=input("Enter the key:")
#     print(student[k])
# except KeyError as k:
#     print("Key is not Present")

# Task 28: String Character Conversion Accept a string and convert each character into an integer. 
# Handle ValueError if a character cannot be converted
# try:
#     s=input("Enter the string:")
#     print(int(s))
# except ValueError as v:
#     print("String can not convert into integer")


# # Task 31: Calculator Application
# def Calculator_app():
#     """Accept two numbers and an operator; handle invalid input and division by zero."""
#     try:
#         num1 = float(input("Enter first number: "))
#         num2 = float(input("Enter second number: "))
#         operator = input("Enter operator (+, -, *, /): ").strip()
#         if operator == "+":
#             result = num1 + num2
#         elif operator == "-":
#             result = num1 - num2
#         elif operator == "*":
#             result = num1 * num2
#         elif operator == "/":
#             result = num1 / num2
#         else:
#             raise ValueError("Invalid operator. Use +, -, * or /.")
#         print("Result:", result)
#     except ValueError as e:
#         print("Input error:", e)
#     except ZeroDivisionError:
#         print("Error: Cannot divide by zero.")
# Calculator_app()



# # Task 32: ATM Withdrawal
# def ATM_withdrawal():
#     """Reject negative, zero, or over-balance withdrawal amounts."""
#     try:
#         balance = float(input("Enter account balance: "))
#         amount = float(input("Enter withdrawal amount: "))
#         if balance < 0:
#             raise ValueError("Account balance cannot be negative.")
#         if amount < 0:
#             raise ValueError("Withdrawal amount cannot be negative.")
#         if amount == 0:
#             raise ValueError("Withdrawal amount must be greater than zero.")
#         if amount > balance:
#             raise ValueError("Insufficient balance.")
#         balance -= amount
#         print("Withdrawal successful.")
#         print("Remaining balance:", balance)
#     except ValueError as e:
#         print("Error:", e)
# ATM_withdrawal()

# Task 33: Student Result Calculation
# def Student_Result():
#     """Accept five marks (0-100) and calculate percentage."""
#     try:
#         total = 0
#         for subject in range(1, 6):
#             marks = float(input(f"Enter marks for subject {subject}: "))
#             if marks < 0 or marks > 100:
#                 raise ValueError("Marks must be between 0 and 100.")
#             total += marks

#         maximum_marks = 5 * 100
#         if maximum_marks == 0:
#             raise ZeroDivisionError("Maximum marks cannot be zero.")
#         percentage = (total / maximum_marks) * 100
#         print("Total marks:", total, "/", maximum_marks)
#         print("Percentage:", percentage, "%")
#     except ValueError as e:
#         print("Invalid marks:", e)
#     except ZeroDivisionError as e:
#         print("Calculation error:", e)
# Student_Result()


# # Task 34: Shopping Bill
# def Shopping_Bill():
#     """Calculate total price after validating price and quantity."""
#     try:
#         price = float(input("Enter product price: "))
#         quantity = int(input("Enter quantity: "))

#         if price < 0:
#             raise ValueError("Price cannot be negative.")
#         if quantity < 0:
#             raise ValueError("Quantity cannot be negative.")

#         total = price * quantity
#         print("Total bill:", total)
#     except ValueError as e:
#         print("Invalid input:", e)
# Shopping_Bill()

# # Task 35: Electricity Bill Calculation
# def Electricity_Bill():
#     """Calculate an example electricity bill after validating units."""
#     try:
#         units = float(input("Enter electricity units: "))
#         if units < 0:
#             raise ValueError("Electricity units cannot be negative.")

#         # Example rate: Rs. 5 per unit. Change this rate if your assignment specifies one.
#         rate_per_unit = 5
#         bill = units * rate_per_unit
#         print("Electricity bill: Rs.", bill)
#     except ValueError as e:
#         print("Invalid input:", e)
# Electricity_Bill()


# # Task 36: Employee Salary Calculation
# def Employee_Salary():
#     """Calculate gross salary using basic salary plus 20% HRA and 10% DA."""
#     try:
#         basic_salary = float(input("Enter employee basic salary: "))
#         if basic_salary < 0:
#             raise ValueError("Salary cannot be negative.")

#         hra = basic_salary * 0.20
#         da = basic_salary * 0.10
#         gross_salary = basic_salary + hra + da
#         print("HRA:", hra)
#         print("DA:", da)
#         print("Gross salary:", gross_salary)
#     except ValueError as e:
#         print("Invalid salary:", e)
# Employee_Salary()
    


# # Task 37: Bank Account Transfer
# def Bank_Account_Transfer():
#     """Validate transfer amount and deduct it from sender balance."""
#     try:
#         balance = float(input("Enter sender balance: "))
#         amount = float(input("Enter transfer amount: "))
#         if balance < 0:
#             raise ValueError("Balance cannot be negative.")
#         if amount < 0:
#             raise ValueError("Transfer amount cannot be negative.")
#         if amount == 0:
#             raise ValueError("Transfer amount must be greater than zero.")
#         if amount > balance:
#             raise ValueError("Transfer amount exceeds available balance.")
#         print("Transfer successful.")
#         print("Remaining balance:", balance - amount)
#     except ValueError as e:
#         print("Transfer error:", e)
# Bank_Account_Transfer()



# # Task 38: Ticket Booking
# def Ticket_Booking():
#     """Calculate ticket cost; ticket count must be at least one."""
#     try:
#         tickets = int(input("Enter number of tickets: "))
#         price = float(input("Enter ticket price: "))

#         if tickets < 1:
#             raise ValueError("Number of tickets must be at least one.")
#         if price < 0:
#             raise ValueError("Ticket price cannot be negative.")

#         print("Total ticket cost:", tickets * price)
#     except ValueError as e:
#         print("Booking error:", e)
# Ticket_Booking()


# # Task 39: Mobile Recharge
# def Mobile_Recharge():
#     """Validate a 10-digit mobile number and a positive recharge amount."""
#     try:
#         mobile = input("Enter 10-digit mobile number: ").strip()
#         amount = float(input("Enter recharge amount: "))

#         if not mobile.isdigit() or len(mobile) != 10:
#             raise ValueError("Mobile number must contain exactly 10 digits.")
#         if amount <= 0:
#             raise ValueError("Recharge amount must be greater than zero.")

#         print("Recharge successful for mobile number:", mobile)
#         print("Recharge amount: Rs.", amount)
#     except ValueError as e:
#         print("Recharge error:", e)
# Mobile_Recharge()

# # Task 40: Age-Based Voting
# def Age_Based_Voting():
#     """Display voting eligibility after validating age."""
#     try:
#         age = int(input("Enter your age: "))
#         if age < 0:
#             raise ValueError("Age cannot be negative.")

#         if age >= 18:
#             print("You are eligible to vote.")
#         else:
#             print("You are not eligible to vote.")
#     except ValueError as e:
#         print("Invalid age:", e)
# Age_Based_Voting()


# # Task 41: Login System
# def Login_System():
#     """Check non-empty username/password against example credentials."""
#     try:
#         username = input("Enter username: ").strip()
#         password = input("Enter password: ")
#         if not username or not password:
#             raise ValueError("Username and password cannot be empty.")
#         correct_username = "admin"
#         correct_password = "python123"
#         if username != correct_username:
#             raise PermissionError("Incorrect username.")
#         if password != correct_password:
#             raise PermissionError("Incorrect password.")
#         print("Login successful.")
#     except (ValueError, PermissionError) as e:
#         print("Login failed:", e)
# Login_System()


# # Task 42: Product Stock Management
# def Product_Stock_Management():
#     """Check requested quantity against available stock."""
#     try:
#         stock = int(input("Enter available product stock: "))
#         requested = int(input("Enter requested quantity: "))
#         if stock < 0:
#             raise ValueError("Available stock cannot be negative.")
#         if requested < 0:
#             raise ValueError("Requested quantity cannot be negative.")
#         if requested == 0:
#             raise ValueError("Requested quantity must be greater than zero.")
#         if requested > stock:
#             raise ValueError("Requested quantity exceeds available stock.")
#         print("Order accepted.")
#         print("Remaining stock:", stock - requested)
#     except ValueError as e:
#         print("Stock error:", e)
# Product_Stock_Management()

# # Task 43: Temperature Conversion
# def Temperature_Conversion():
#     """Convert Celsius to Fahrenheit; reject temperatures below absolute zero."""
#     try:
#         celsius = float(input("Enter temperature in Celsius: "))
#         if celsius < -273.15:
#             raise ValueError("Temperature cannot be below absolute zero (-273.15 C).")

#         fahrenheit = (celsius * 9 / 5) + 32
#         print("Temperature in Fahrenheit:", fahrenheit)
#     except ValueError as e:
#         print("Temperature error:", e)
# Temperature_Conversion()


# # Task 44: Loan Eligibility
# def Loan_Eligibility():
#     """Validate salary and loan amount, then check minimum salary."""
#     try:
#         salary = float(input("Enter monthly salary: "))
#         loan_amount = float(input("Enter loan amount: "))
#         if salary < 0:
#             raise ValueError("Salary cannot be negative.")
#         if loan_amount < 0:
#             raise ValueError("Loan amount cannot be negative.")
#         minimum_salary = 15000
#         if salary < minimum_salary:
#             raise ValueError(f"Monthly salary must be at least Rs. {minimum_salary}.")
#         print("Basic salary requirement satisfied.")
#         print("Loan amount entered: Rs.", loan_amount)
#         print("Final loan approval depends on the lender's criteria.")
#     except ValueError as e:
#         print("Loan eligibility error:", e)
# Loan_Eligibility()

# # Task 45: Employee Attendance
# def Employee_Attendance():
#     """Validate present days and calculate attendance percentage."""
#     try:
#         working_days = int(input("Enter total working days: "))
#         present_days = int(input("Enter present days: "))

#         if working_days <= 0:
#             raise ValueError("Total working days must be greater than zero.")
#         if present_days < 0:
#             raise ValueError("Present days cannot be negative.")
#         if present_days > working_days:
#             raise ValueError("Present days cannot exceed working days.")

#         percentage = (present_days / working_days) * 100
#         print("Attendance percentage:", percentage, "%")
#     except ValueError as e:
#         print("Attendance error:", e)
# Employee_Attendance()


# # ---------------- SECTION 4: ADVANCED EXCEPTION HANDLING ----------------

# # Task 46: Custom Age Exception
# class InvalidAgeError(Exception):
#     """Raised when age is outside the permitted range."""


# def Custom_Age_Exception():
#     try:
#         age = int(input("Enter age: "))
#         if age < 18 or age > 100:
#             raise InvalidAgeError("Age must be between 18 and 100.")
#         print("Valid age:", age)
#     except ValueError:
#         print("Invalid input: Enter age as a whole number.")
#     except InvalidAgeError as e:
#         print("Age error:", e)
# Custom_Age_Exception()

# # Task 47: Custom Salary Exception
# class InvalidSalaryError(Exception):
#     """Raised when salary is below the minimum required salary."""


# def Custom_Salary_Exception():
#     try:
#         salary = float(input("Enter employee salary: "))
#         if salary < 15000:
#             raise InvalidSalaryError("Salary must be at least Rs. 15,000.")
#         print("Valid salary:", salary)
#     except ValueError:
#         print("Invalid input: Enter salary as a number.")
#     except InvalidSalaryError as e:
#         print("Salary error:", e)
# Custom_Salary_Exception()


# # Task 48: Custom Password Exception
# class InvalidPasswordError(Exception):
#     """Raised when password does not meet the required rules."""


# def Custom_Password_Exception():
#     try:
#         password = input("Enter password: ")

#         if len(password) < 8:
#             raise InvalidPasswordError("Password must contain at least 8 characters.")
#         if not any(char.isdigit() for char in password):
#             raise InvalidPasswordError("Password must contain at least one digit.")
#         if not any(char.isupper() for char in password):
#             raise InvalidPasswordError("Password must contain at least one uppercase letter.")

#         print("Password accepted.")
#     except InvalidPasswordError as e:
#         print("Password error:", e)
# Custom_Password_Exception()

# # Task 49: Custom Marks Exception
# class InvalidMarksError(Exception):
#     """Raised when marks are outside the range 0-100."""


# def Custom_Marks_Exception():
#     try:
#         marks = float(input("Enter marks: "))
#         if marks < 0 or marks > 100:
#             raise InvalidMarksError("Marks must be between 0 and 100.")
#         print("Valid marks:", marks)
#     except ValueError:
#         print("Invalid input: Enter marks as a number.")
#     except InvalidMarksError as e:
#         print("Marks error:", e)
# Custom_Marks_Exception()


# Task 50: Custom Balance Exception
# class InsufficientBalanceError(Exception):
#     """Raised when withdrawal exceeds the available bank balance."""
# def Custom_Balance_Exception():
#     try:
#         balance = float(input("Enter bank balance: "))
#         amount = float(input("Enter withdrawal amount: "))
#         if balance < 0:
#             raise ValueError("Bank balance cannot be negative.")
#         if amount < 0:
#             raise ValueError("Withdrawal amount cannot be negative.")
#         if amount > balance:
#             raise InsufficientBalanceError("Insufficient balance for this withdrawal.")
#         print("Withdrawal successful.")
#         print("Remaining balance:", balance - amount)
#     except ValueError as e:
#         print("Invalid input:", e)
#     except InsufficientBalanceError as e:
#         print("Transaction error:", e)
# Custom_Balance_Exception()

# Task 51: Use of Else Block Accept two numbers and perform division inside a try block. 
# Handle ZeroDivisionError in except. Display the division result inside else if no exception occurs
# try:
#     num1 = float(input("Enter first number: "))
#     num2 = float(input("Enter second number: "))

#     result = num1 / num2

# except ZeroDivisionError:
#     print("Cannot divide by zero!")

# else:
#     print("Division result:", result)

# Task 52: Use of Finally Block Accept two numbers and perform division. 
# Handle division by zero. Display Program Completed inside finally whether an exception occurs or not
# try:
#     num1 = float(input("Enter first number: "))
#     num2 = float(input("Enter second number: "))

#     result = num1 / num2
#     print("Division result:", result)

# except ZeroDivisionError:
#     print("Cannot divide by zero!")

# finally:
#     print("Program Completed")



# Task 53: Multiple Except Blocks Accept a list from the user and access an element, convert it to integer, and divide it by another number.
# Handle IndexError, ValueError, and ZeroDivisionError using separate except blocks

# try:
#     l1 = eval(input("Enter list elements separated by space: "))

#     index = int(input("Enter index: "))
#     num = int(l1[index])

#     divisor = int(input("Enter divisor: "))

#     result = num / divisor
#     print("Division result:", result)

# except IndexError:
#     print("Index out of range!")

# except ValueError:
#     print("Invalid value! Please enter an integer.")

# except ZeroDivisionError:
#     print("Cannot divide by zero!")


# Task 54: Exception Propagation Create Function1(), Function2(), and Function3(). Call them in sequence. 
# Generate a ZeroDivisionError inside Function3() and handle the exception in Function1()
# def Function1():
#     try:
#         Function2()
#     except ZeroDivisionError:
#         print("Cannot divide by zero!")
# def Function2():
#     Function3()

# def Function3():
#     num1 = 10
#     num2 = 0
#     result = num1 / num2
#     print(result)
# Function1()


# Task 55: Raise and Handle Exception Accept the user's age. If age is less than 18, raise an exception manually using raise.
# Handle the exception using try and except
# try:
#     age=int(input("Enter the age:"))
#     if age<18:
#         raise Exception("Age must be 18 or above 18")
#     print("Valid age")
# except ValueError as v:
#     print("Please enter a valid integer")
# except Exception as e:
#     print(e)

# Task 56: Assertion Error Accept student marks from the user. 
# Use assert to verify that marks are between 0 and 100. Handle AssertionError and display a suitable message
# try:
#     marks=float(input("Enter student marks:"))
#     assert 0<=marks<=100 ,"Marks must be between 0 and 100"
#     print("Valid Marks:",marks)
# except ValueError as v:
#     print("Please enter valid numeric marks.")
# except AssertionError as e:
#     print(e)

# Task 57: File Not Found Error Accept a filename from the user and attempt to open it in read mode.
# Handle FileNotFoundError if the file does not exist
# try:
#     file=input("Enter the filename :")
#     with open(file,"r") as f:
#         content=f.read()
#         print(content)
# except FileNotFoundError as e:
#     print("File not found")


# Task 58: File Reading Error Open a text file and read its contents. 
# Handle FileNotFoundError, PermissionError, and IsADirectoryError. Display appropriate error messages
# try:
#     filename = input("Enter file name: ")
#     file = open(filename, "r")
#     data = file.read()

#     print("File contents:")
#     print(data)

#     file.close()

# except FileNotFoundError:
#     print("Error: File not found!")
# except PermissionError:
#     print("Error: Permission denied!")
# except IsADirectoryError:
#     print("Error: Given path is a directory, not a file!")

# Task 59: File Writing Error Accept filename and content from the user and write the content into a file. 
# Handle exceptions that may occur during file writing. Use finally to display File operation completed
try:
    filename=input("Enter filename:")
    content=input("Enter content to write into the file:")
    with open("demo.txt","w") as f:
        f.write(content)
except FileNotFoundError:
    print(" File not found")

# --------------------------------------------------------------------------------------------------------

# class InvalidAgeError(Exception):
#     pass

# def register_voter(age):
#     if age <18:
#         raise InvalidAgeError("Age must be 18 or above to register")
#     print("voter register successfully")

# try:
#     register_voter(15)
# except InvalidAgeError as e :
#     print("registration failed :",e)

# --------------------------------------------------------------------------------------------------------

# class NegativeValueError(Exception):
#     def __init__(self,value,message="Negative values are not allowed"):
#         self.value = value
#         self.message = message
#         super().__init__(f"{message}:{value}")

# def square_root(x):
#     if x < 0:
#         raise NegativeValueError(x)
#     return x ** 0.5

# try:
#     result = square_root(-25)
# except NegativeValueError as e:
#     print(f"Error : {e},value :{e.value}")

# --------------------------------------------------------------------------------------------------------

# class OddvalueError(Exception):
#     def __init__(self, value, message="Odd numbers are not allowed"):
#         self.value = value
#         self.message = message
#         super().__init__(f"{message}: {value}")


# def allow_only_even(x):
#     if not isinstance(x, int) or isinstance(x, bool):
#         raise TypeError("Input must be an integer.")
#     if x % 2 != 0:
#         raise OddvalueError(x)
#     return f"{x} is valid (even)."


# try:
#     result = allow_only_even(3)
#     print(result)
# except OddvalueError as e:
#     print(f"Error: {e}, value: {e.value}")
# except TypeError as e:
#     print(f"Type error: {e}")
        
# --------------------------------------------------------------------------------------------------------

# class BankingError(Exception):
#     pass

# class InsuffiicientFundsError(BankingError):
#     def __init__(self,balance,withdraw_amount):
#         self.balance=balance
#         self.withdraw_amount=withdraw_amount
#         super().__init__(f"Balance: ₹{balance}, Withdrawl :₹{withdraw_amount}")

# class InvalidAccountError(BankingError):
#     pass

# def withdraw(balance,amount):
#     if balance < amount:
#         raise InsuffiicientFundsError(balance,amount)
#     print("withdraw sucessful")

# try:
#     withdraw(500,2000)
# except BankingError as e:
#     print("Bank Error :",e)

# --------------------------------------------------------------------------------------------------------

# class DataValidationError(Exception): pass

# def conver_data(value):
#     try:
#         return int(value)
#     except ValueError as e:
#         raise DataValidationError("Conversion failed") from e

# try:
#     conver_data("abc")
# except DataValidationError as e:
#     print("Custome Exception :",e)
#     print("Original cause :",e.__cause__)

# --------------------------------------------------------------------------------------------------------

# import logging

# logging.basicConfig(level=logging.ERROR)

# class FileProcessingError(Exception):
#     def __init__(self,filename,msg):
#         self.filename = filename
#         super().__init__(f"{msg} | File :{filename}")

# def process_file(name):
#     try:
#         with open(name,'r') as f:
#             return f.read()
#     except FileNotFoundError as e :
#         logging.error(f"File not Found :{name}")
#         raise FileProcessingError(name,"Unable to process file") from e

# try:
#     process_file("data.txt")
# except FileProcessingError as e:
#     print("Caught custom exception :",e)

# --------------------------------------------------------------------------------------------------------

# class EcommerceError(Exception): pass
# class PaymentfailedError(EcommerceError): pass
# class OutOfStockError(EcommerceError): pass
# class InvalidCouponError(EcommerceError): pass

# def place_order(item,stock,coupon=None):
#     if stock <= 0:
#         raise OutOfStockError(f"{item} is out of stock")
#     if coupon and coupon !="DISCOUNT50":
#         raise InvalidCouponError(f"Coupon {coupon} is invalid")
#     if not process_payment():
#         raise PaymentfailedError("Payment Could not be Completed")

# def process_payment():
#     import random
#     return random.choice([True,False])

# try:
#     place_order("laptop",stock=10,coupon ="SAVE20")
# except EcommerceError as e:
#     print("Order Error :",e)

# --------------------------------------------------------------------------------------------------------

# class ValidationError(Exception):pass
# class MissingFieldError(ValidationError): pass
# class InvalidEmailError(ValidationError): pass

# def validate_user(user):
#     errors=[]
#     if not user.get("name"):
#         errors.append(MissingFieldError("Missing Name"))
#     if "@" not in user.get("email",""):
#         errors.append(InvalidEmailError("invalid Email format"))
#     if errors:
#         raise ExceptionGroup("Validation Failed",errors)

# try:
#     validate_user({"email":"userexampple.com"})
# except* MissingFieldError as e:
#     print("Missing Field Errors:",e)
# except* InvalidEmailError as e :
#     print("Invalid Email Errors :",e)

import re

def login():

    try:
        email = input("Enter your email: ").strip()
        password = input("Enter your password: ")

        # Empty field validation
        if not email and not password:
            raise ValueError("Email and password are required.")

        if not email:
            raise ValueError("Please enter your email.")

        if not password:
            raise ValueError("Please enter your password.")

        # Email validation
        pattern = r'^[\w.-]+@[\w.-]+\.\w+$'

        if not re.match(pattern, email):
            raise ValueError("Invalid email format.")

        # Password validation
        if len(password) < 6:
            raise ValueError("Password must contain at least 6 characters.")

        # Demo credentials
        correct_email = "user@gmail.com"
        correct_password = "123456"

        if email != correct_email:
            raise ValueError("Incorrect email address.")

        if password != correct_password:
            raise ValueError("Incorrect password.")

        print("Login successful! Welcome back.")

    except ValueError as e:
        print("Error:", e)

    except Exception:
        print("Something went wrong. Please try again.")


login()
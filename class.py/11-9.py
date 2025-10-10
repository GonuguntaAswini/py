# Types of variables :
# they are 2 types of variables.
#   1. Instance variables, 2. Static variables

# 1. Instance variable :- Any variable whose value is depend on object then it is called as instance variables.
#        - instance variable using an instance it is possible.
#        - class variable using an instance is possible.
#        - instance variable using an class name is not allowed.
#        - class variable using class name is possible.
# Static variable :- You don't need object to say its value.

# class Calc:
#     def __init__(self):
#         return a + b
#     def sub (self, a, b):
#         return a -b
#     def show_details(self):
#         print(self.id, self.mfg_date)
    
      

# Types of methods :
# they are 3 types of methods.
#   1.Instance method, 2. class method, 3. static method

# 1. Instance method :- Any method which has using atleast one instance variable is called as instance method.

# 2. Class method :- In this types of methods we have only class or static variable is called class method.
# @classmethod
# def change_company_name (cls, new_comp_name):
#     cls.company_name = new_comp_name
    
# 3. Static method :- 
# @staticmethod
# def connect_to_databse(db_username, db_password):
#     num1 = 10 +20
#     print('connecting to databse')
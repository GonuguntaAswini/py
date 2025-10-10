# OOPS => Object oriented programming system.

# POP => procedural programming.
# some disadvantages on pop.
#    1. not organised
#    2. Reusability of code
#    3. Security

#OOPS => there is Class and Object

# Class: 
# An entity has some data and some behaviour.
# data store the variables and behaviour is methods
# methods can call the using objective.

# methods
class Calc:  # Class is a buleprint of object
    def add (self, a, b):  # add is calculater, self is atomatic pass
        return a + b
    def sub (self, a, b):
        return a - b
c1 = Calc()  
c2 = Calc()
c3 = Calc()
c4 = Calc()
c5 = Calc()

c1.add(2, 3)
print(c2.sub(3, 9))

# variables :- two ways in which i can associte data to object
#    1. manual :- 
#    2. Automatic or constructor
# Every calc will have id, mfg_date
c1.id = 1
c2.id = 3
c3.mfg_date = '10-09'
c2.mfg_date = '09-09'
c1.mrp = 369

print(c1.id, c3.mfg_date)

# constructor - constructor it is special type of method. which runs every time create a object automatically. 
#              the constructor has some name "__init__(self)". 
#  self- it will give refernce to the object. that you are currently working on.
class Calc:
    def __init__(self, id1, mfg_date1):
        print('Calc object create')
    # def add 
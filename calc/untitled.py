# is_logged_in = True 
# if is_logged_in:
#     print("welcome back!")

# age = 20 
# if age >= 18:
#     print("you are an adult")
#     print("you can solve")
#     print("you have full legal rights")

# a = 33
# b = 33
# if b > a:
#     print("b is greater than a ")
# elif a == b:
#     print("a and b are equal")

# score = 75
# if score >= 90:
#     print("Grade: A")
# elif score >= 80:
#     print("Grade : B")
# elif score >= 70:
#     print("Grade : C")
# elif score >= 60:
#     print("Grade : D")



# day = 4

# if day == 1:
#   print("Monday")
# elif day == 2:
#   print("Tuesday")
# elif day == 3:
#   print("Wednesday")
# elif day == 4:
#   print("Thursday")
# elif day == 5:
#   print("Friday")
# elif day == 6:
#   print("Saturday")
# elif day == 7:
#   print("Sunday")

# a = 200
# b = 33
# if b > a:
#     print("b is greater than a")
# elif a == b:
#     print("a and b are equal")
# else:
#     print("a is greater than b")


# a = 200
# b = 33
# if b > a:
#     print("b is greter than a")
# else:
#     print("b is not greater than a")

# number = 7

# if number % 2 == 0:
#     print("The number is even")
# else:
#     print("The number is odd")

# temperature = 22

# if temperature > 30:


# a = 5
# b = 2
# if a > b: print("a is greater than b")

# a = 2
# b = 330
# print("A") if a > b else print("B")

# a = 10
# b = 20
# bigger = a if a>b else b
# print("Bigger is ", bigger)

# a = 10 
# b = 20 
# bigger = a if a > b else b
# print("Bigger is", bigger)

# a = 200
# b = 33
# c = 500
# if a > b and c > a:
#     print("Both conditions are True")

# def myfunction (*numbers):
#     if len(numbers) == 0:
#         return None
#     maxNum = numbers[0]
#     for num in numbers:
#         if num > maxNum:
#             maxNum = num
#     return maxNum
# print(myfunction(3,7,8,9))

# import datetime

# x = datetime.datetime.now()
# print(x)


# class Person:
#     def __init__(self,name,age):
#         self.name = name 
#         self.age = age 

#     def myfunc(self):
#         print("Hello ji hamara naam hai : " +self.name)
#         print("hello ji meri age hai :",self.age)

# p1 = Person("ridhima ", 24)
# p1.myfunc()
# print(p1.name)

#adding new properties to the class

# class Person:
#     def __init__(self,name):
#         self.name = name

# p1 = Person("Ritesh")

# p1.age = 25
# p1.city = "SAsaram"

# print(p1.city)
# print(p1.age)

# class Person:
#     lastname = ""

#     def __init__(self,name):
#         self.name = name

# p1 = Person("ritesh")
# p2 = Person("raj")

# Person.lastname = "mohanjodaro"

# print(p1.lastname)
# print(p2.lastname)


# class Student:
#     def __init__(self,name,grade):
#         self.name  = name
#         self.grade  = grade

# s1 = Student("Anna","A")

# print(s1.grade)

# s1.grade = "B"

# print(s1.grade)

# class Person:
#     def __init__(self,name):
#         self.name = name 

#     def greet(self):
#         print("Hello, my name is "+ self.name)

# p1 = Person("Emil")
# p1.greet()


# class Calculator:
#     def add(self,a,b):
#         return a + b
#     def multiply(self,a,b):
#         return a*b
# calc = Calculator()
# print(calc.add(5,3))
# print(calc.multiply(4,7))

#we can use methods to modify property value

# class Person:
#     def __init__(self,name,age):
#         self.name  = name
#         self.age = age

#     def celebrate_birthday(self):
#         self.age  += 1
#         print(f"Happy birthday! you are now {self.age}")

# p1 = Person("Linus",25)
# p1.celebrate_birthday()
# p1.celebrate_birthday()

#the __str__() method

# class Person:
#     def __init__(self,name,age):
#         self.name = name
#         self.age  = age
#     def __str__(self):
#         return f"{self.name} ({self.age})"
    
# p1 = Person("Tobias",35)
# print(p1)

# class Rectangle:
#     def __init__(self,width,height):
#         self.width = width
#         self.height = height

#     def area(self):
#         return self.width * self.height
    
# r1 = Rectangle(5,3)

# print(r1.area())

#single inhertance
# class vehicle:
#     def vehicle_info(self):
#         print('inside vehicle class')

# class car(vehicle):
#     def car_info(self):
#         print("inside car class")

# car = car()

# car.vehicle_info()
# car.car_info()

# class person:
#     def person_info(self,name , age):
#         print("inside person class")
#         print("name:",name,"age",age)

# class company:
#     def company_info(self,company_name,location):
#         print("inside company class")
#         print("name:",company_name,"location",location)

# class employee(person,company):
#     def employee_info(self,salary,skill):
#         print("inside employee class")
#         print("salary",salary,"skill",skill)


# emp = employee()

# emp.person_info("jessa",23)
# emp.company_info("google","atlanta")

# class company:
#     def company_name(self):
#         return "google"

# class employee(company):
#     def info(self):
#         #calling the super() method 
#         c_name = super().company_name()
#         print("jessa works at",c_name)

# emp = employee()
# emp.info()

# print(issubclass(employee,company))

# class Animal:
#     def __init__(self,name):
#         self.name= name
    
#     def speak(self):
#         print(self.name)

# class Dog(Animal):
#     pass

# d1 = Dog("Rex")
# d1.speak()

# class Student:
#     def __init__(self,name,rollno,marks):
#         self.name = name
#         self.rollno = rollno
#         self.marks = marks
#     def talk(self):
#         print("hello my name is "+self.name)
#         print("my rollno is:",self.rollno)
#         print("my marks are:",self.marks)

# s1 = Student("Ritesh",34,344)
# s1.talk()


# def __init__(self,name):
#     self.name = name

# class Test:
#     def __init__(self):
#         print("constructor execution")
#     def m1(self):
#         print("method execution...")

# t1 = Test()
# t2 = Test()
# t3 = Test()
# t1.m1()

# class Student:
#     def __init__(self,x,y,z):
#         self.name = x
#         self.rollno = y
#         self.marks = z

#     def display(self):
#         print("Studentname:{}\nRoll no{}\nmarks:{}".format(self.name,self.rollno,self.marks))

# S1 = Student("Durga",101,80)
# S1.display()
# s2 = Student("Sunny",102,100)
# s2.display()

# class Employee:

#     def __init__(self):
#         self.eno = 100
#         self.ename = "Durga"
#         self.esal = 10000

# e = Employee()
# print(e.__dict__)

# class Test:
#     def __init__(self):
#         self.a = 10
#         self.b = 30

#     def m1(self):
#         self.c = 30

# t = Test()
# t.m1()
# print(t.__dict__)

class Test:

    def __init__(self):
        self.a = 10
        self.b = 30
    def m1(self):
        self.c = 50

t = Test()
# t.m1()
# t.d = 40
print(t.__dict__)

# class Test:

#     def __init__(self):
#         self.a = 10
#         self.b = 30
#     def display(self):
#      print(self.a)
#      print(self.b)

# t = Test()
# t.display()
# print(t.a,t.b)

# class Test:
#     def __init__(self):
#         self.a = 20
#         self.b = 33
#     def m1(self):
#         del self.b

# t = Test()
# print(t.__dict__)
# t.m1()
# print(t.__dict__)
# del t.a
# print(t.__dict__)

# class Test:
#     def __init__(self):
#         self.a = 10
#         self.b = 30
# t1 = Test()
# t1.a = 888
# t1.b = 999
# t2 = Test()
# print("t1:",t1.a,t1.b)
# print("t2:",t2.a,t2.b)

# class Student:
#     students = []

#     def __init__(self, name):
#         self.name = name
#         Student.students.append(self)

#     @classmethod
#     def total_students(cls):
#         return len(cls.students)

# # Usage
# s1 = Student("Ritesh")
# s2 = Student("Anita")

# print(Student.total_students())  # Output: 2

# class Test:
#     a = 10
#     def __init__(self):
#         Test.b = 20
#     def m1(self):
#         Test.c = 30
#     @classmethod
#     def m2(cls):
#         cls.d1 =40
#         Test.d2 = 400
#     @staticmethod
#     def m3():
#         Test.e = 50

# print(Test.__dict__)
# t = Test()
# print(Test.__dict__)
# t.m1()
# print(Test.__dict__)
# Test.m2()
# print(Test.__dict__)

# class Test:
#     a = 10
#     @classmethod
#     def m1(cls):
#         del cls.a
# Test.m1()
# print(Test.__dict__)

# class Test:
#     a = 10
#     def __init__(self):
#         Test.b = 20
#         del Test.a
#     def m1(self):
#         Test.c = 30
#         del Test.b
#     @classmethod
#     def m2(cls):
#         cls.d = 40
#         del Test.c
#     @staticmethod
#     def m3():
#         Test.e = 50
#         del Test.d
# print(Test.__dict__)
# t = Test()
# print(Test.__dict__)
# t.m1()
# print(Test.__dict__)
# Test.m2()


# import sys
# class Customer:
#     bankname = "RiteshBank"
#     def __init__(self,name,balance = 0.0):
#         self.name = name
#         self.balance = balance
#     def deposit(self,amt):
#         self.balance = self.balance + amt
#         print("Balance after deposit:",self.balance)
#     def withdraw(self,amt):
#         if amt > self.balance:
#             print("insufficient funds.. cannot perform thsi op")
#             sys.exit()
#         self.balance = self.balance-amt
#         print("balance after withdraw:",self.balance)

# print("Welcome to",Customer.bankname)
# name = input("Enter you name:")
# c = Customer(name)
# while True:
#     print("d-Deposit \nw-Withdraw \ne-exit")
#     option = input("Choose you option:")
#     if option =="d" or option=="D":
#         amt = float(input("Enter amount:"))
#         c.diposit(amt)
#     elif option == "w " or option=="W":
#         amt = float(input("Enter amount"))
#         c.withdraw(amt)
#     elif option=="e" or option == "E":
#         print("thanks for banking")
#         sys.exti()
#     else:
#         print("invalid option..plz choose valid option")


import tkinter as tk
from tkinter import messagebox

class Customer:
    bankname = "RiteshBank"

    def __init__(self, name, balance=0.0):
        self.name = name
        self.balance = balance

    def deposit(self, amt):
        self.balance += amt
        messagebox.showinfo("Deposit", f"Balance after deposit: {self.balance}")

    def withdraw(self, amt):
        if amt > self.balance:
            messagebox.showerror("Error", "Insufficient funds.. cannot perform this operation")
        else:
            self.balance -= amt
            messagebox.showinfo("Withdraw", f"Balance after withdraw: {self.balance}")


# GUI Application
def create_app():
    root = tk.Tk()
    root.title(Customer.bankname)

    tk.Label(root, text="Welcome to " + Customer.bankname, font=("Arial", 14)).pack(pady=10)

    tk.Label(root, text="Enter your name:").pack()
    name_entry = tk.Entry(root)
    name_entry.pack()

    def start_session():
        name = name_entry.get()
        if not name:
            messagebox.showwarning("Input Error", "Please enter your name")
            return
        global customer
        customer = Customer(name)
        messagebox.showinfo("Welcome", f"Hello {name}, your account is ready!")

    tk.Button(root, text="Start Banking", command=start_session).pack(pady=5)

    tk.Label(root, text="Enter amount:").pack()
    amount_entry = tk.Entry(root)
    amount_entry.pack()

    def deposit_action():
        try:
            amt = float(amount_entry.get())
            customer.deposit(amt)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number")

    def withdraw_action():
        try:
            amt = float(amount_entry.get())
            customer.withdraw(amt)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number")

    tk.Button(root, text="Deposit", command=deposit_action).pack(pady=5)
    tk.Button(root, text="Withdraw", command=withdraw_action).pack(pady=5)
    tk.Button(root, text="Exit", command=root.quit).pack(pady=5)

    root.mainloop()


if __name__ == "__main__":
    create_app()







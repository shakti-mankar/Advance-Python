#========== Name Error ====================


# class Parent:
#     price=1000
#     def __init__(self,title,branch):
#         self.t = title
#         self.b = branch


# obj = book('python book'  'IT')
# print(obj.p)



#============== Attribute Error ==================

# class Car:
#     def __init__(self , brand):

#         self.brand = brand

# my_car = Car("Tesla")

# my_car.drive


#================ Type error ===================

# class Add:
#     def __init__(self , sub):
#         self.a = add 

#         print(x/y)

# x = int(input("Enter a value"))
# y = int(input("Enter a value"))

# obj = Add()


#============= value error =====================

# x = 1000

# y = int(input("Enter a value:"))

# z = x/y

# print(y)

# #============= Indentation Error ======================


class Student:
    l = [1,2,3,4,5,6,7,8,9]
    def firstclass(self, rollno):
        self.r = rollno
        rollno = l

obj = Student()

    obj.r(10)


#============= lookup error ====================



# IndexError example
numbers = [10, 20, 30]
try:
    print(numbers[5])  

except LookupError as e:


    print("LookupError occurred:", e)


# KeyError example


student = {"name": "Shakti", "age": 22}


try:


    print(student["rollno"])   

except LookupError as e:

    print("LookupError occurred:", e)
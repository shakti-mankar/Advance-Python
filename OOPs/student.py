# class student:
#     "Student object data"
#     school_name = 'SHSS'
    
#     def __init__(self):
#         print("Constructor called")


# print(id(student))
# print(student.school_name)





# #================  Same address =======================

# class student:
#     pass

# obj1 = student
# print(id(student))

# obj2 = student
# print(id(student))

# obj3 = student
# print(id(student))

# #methods in class 
# print(dir(student))




# #===================== variables in class  =======================================

# class student:
#     '''this is OOPS concept'''

#     x=10
#     y=20
#     z=30

#     def show():
#         print("This is OOps class")

# #print(dir(student))
# # print(student.__doc__)
# # print(student.__module__)
# # print(student.__dict__)

# print(student.__init__)    



#====================== 2 same address and 1 diff====================================

# class student:
#     pass

# print(id(student))

# obj1 = student
# print(id(obj1))

# obj2 = student()
# print(id(obj2))



# topics covered today :- class, self , constructor , object
#==================== constructor automatically call when we call in onbject ==============================
# self is a referrence variable which holds address of current class's currnt object



# class student:
#     school = 'SHSS'
#     def __init__(self):
#         print(id(self))



# print(id(student))

# obj = student()


# obj1 = student()


# print(id(obj))



#-====================== Instance variable ==============================================

# class student:
#     def __init__(self,name,rollno):
#         self.n = name
#         self.r = rollno

# obj = student('shakti',12)
# obj.c = '12345'



#-====================== Instance method ==============================================

# class Student:
#     def __init__(self,name,rollno):
#         self.n = name
#         self.r = rollno

#     def addnew(self,contact):
#         self.c = contact


# obj=Student('shakti',123)
# obj.addnew(6232711)
# obj.school = 'OIS'



#-====================== Instance method calling ==============================================

# class Student:
#     def __init__(self , name , rollno):
#         self.n = name
#         self.r = rollno
#         print(self.n,self.r)


#     def addnew(self,contact):
#         self.c = contact
#         print(self.n,self.r,self.c)


# obj = Student('shakti',123)
# obj.addnew(123456)
# print(obj.n,obj.c,obj.c)




#=====================class variable ================================================
# class varibale  :- aisa variable jiska object change krne pr bhi value same rehti hai use hum 



# class Student:
#     school = 'OIS'

#     def __init__(self,name,rollno):
#         self.n = name
#         self.r = rollno

#         print(self.n,self.r)


#     def addnew(self,contact):
#         self.c = contact
#         print(self.n,self.r,self.c)


# obj1 = Student('Shakti' , 123)
# obj2 = Student('Raj',234)
# obj3 = Student('Rahul' , 345)

# print(obj1.school, obj2.school , obj3.school)





#============================== outside class variable declaration and calling  ================================='


# class Student:
#     school = "OIS"

#     def __init__(self, name , rollno):
#         self.n = name
#         self.r = rollno

#         Student.p = 'python'

#     def addnew(self):
#         school.school_city = 'Bhopal'

#     @classmethod 
#     def update_or_create(cls):
#         cls.school.school_code = 1011
    


# obj = Student('Shakti',123)
# obj.addnew()
# obj.update_or_create





#=============================== calling of class variable ==================================================


# class Student:
#     school = 'OIS'

#     def __init__(self , name , rollno):
#         self.n = name
#         self.r = rollno
#         print(Student.school)
#         Student.principle = 'Python'

#     def addnew(self):
#         Student.school_code = 1212


#     def show(self):
#         print(Student.school, Student.principle , Student.school_code)


#     @classmethod 
#     def create_or_update(cls):
#         print(Student.school, Student.principle)

# obj = Student('Shakti' ,121)
# obj.addnew()
# obj.show()

# obj.create_or_update()

# Student.school_city = 'Bhopal'

# Student.scho





# class Student:
#     school = 'OIS'

#     def _init_(self , name , rollno):
#         self.n = name
#         self.r = rollno
#         print(Student.school)
#         Student.principle = 'Python'

#     def addnew(self):
#         Student.school_code = 1212


#     def show(self):
#         print(Student.school, Student.principle , Student.school_code)


#     @classmethod 
#     def create_or_update(cls):
#         cls.course="BCA"
#         print(Student.school, Student.principle , Student.school_city)

# #call
# obj=Student('Shakti' , 123)
# obj.addnew()
# obj.show()
# Student.school_city="bhopal"
# obj.create_or_update()
# print(Student.school , Student.principle , Student.school_city , Student.course)





# class Student:
#     school = 'OIS'

#     def __init__(self, name, rollno):   # ✅ fixed constructor name
#         self.n = name
#         self.r = rollno
#         print(Student.school)
#         Student.principle = 'Python'    # ✅ define class variable

#     def addnew(self):
#         Student.school_code = 1212

#     def show(self):
#         print(Student.school, Student.principle, Student.school_code)

#     @classmethod
#     def create_or_update(cls):
#         cls.course = "BCA"
#         print(Student.school, Student.principle, Student.school_city)

# # call
# obj = Student('Shakti', 123)
# obj.addnew()
# obj.show()
# Student.school_city = "bhopal"
# obj.create_or_update()
# print(Student.school, Student.principle, Student.school_city, Student.course)





#================================ local variable =========================================



# class Student:
#     def __init__(self,name,rollno):
#         self.n = name
#         self.r = rollno
#         x = 10
#         print(x)

#     def show(self):
#         y = 10
#         print(y)
#         print(x)


# obj = Student('shakti' ,121)
# obj.show()





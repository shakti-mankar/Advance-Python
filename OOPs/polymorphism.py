# #on the basis of function  -> we achieve code reusability

# s = 'python'
# l=[1,2,3,4,'python']

# print(len(s))
# print(len(l))

# #=======================================




# #=======================================


# class Student:
#     pass

# print(dir(Student))


#=================================================================================================================
# polymorphism   -> method overloading -> python  not supported

class Student:
    def add(self,x,y):
        print(x+y)

    def add(self,x,y,z):
        print(x+y+z)

    def add(self,x,y,z,p):
        print(x+y+z+p)


obj = Student()

# obj.add(10,20)   // Error
# obj.add(10,20,30)  // Error

obj.add(10,20,30,40)







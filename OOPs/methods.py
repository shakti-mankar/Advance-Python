#============================ class method -> self instead of self =============================



# class Book:
#     price=100
#     def __init__(self,title , branch):
#         self.t = title
#         self.b = branch



# obj = Book('python book' , 'IT' )
# print(obj.price)

# obj2 = Book("Python Book" , 'IT')
# print(obj2.price)


#============================ class method -> self instead of self =============================

# to update value of an variable


# class Book:
#     Price=100
#     def __init__(self , title , branch):
#         self.t = title
#         self.b = branch


#     @classmethod 
#     def update_price(cls,newprice):
#         cls.Price = newprice


# obj = Book('python' , "IT")
# print(obj.Price)

# x = float(input("Enter new price :"))
# obj.update_price(x)
# print(obj.Price)




#============================ Static method -> niether self nor cls =============================

# class Book:
#     price=100

#     def __init__(self,title , branch):
#         self.t = title
#         self.b = title

#     @staticmethod

#     def add(x,y):
#         print(x+y)

# obj = Book('x1' , 111)
# obj.add(10,20 )



#============================ Static method -> niether self nor cls =============================


# class Student:
#     x=10
#     def __init__(self,name):
#         self.n = name                                 //  error
        
#     def show():
#         print(self.n,cls.x)


# obj = Student('Shakti')
# obj.show()




class Student:
    x = 10
    def __init__(self,name):
        self.n = name

    @staticmethod
    def greet(name):
        print(f'Welcome {name}')

obj = Student('shakti')
x = obj.n
obj.greet(x)




        
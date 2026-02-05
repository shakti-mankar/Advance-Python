# PROPERTIES

# 1 . Abstraction
# 2 . Escapsulation
# 3 . Inheritance  -> method overriding -> python supported 
# 4 . polymorphism   -> method overloading -> python  not supported


#  Inheritance 

#Types of inheritance

# 1. Single level :-   pass
# 2.  Multi-level :-   pass
# 3. multiple-level :- pass
# 4 . hierachical :- 
# 5 . Hybrid :- pass







#========================== INHERITANCE  type 1 ============================================

# class Parent:
#     city='Bhopal'

#     def car(self):
#         print("Car form Bhopal")


# class chile(Parent):
#     pass


# obj = chile()
# print(obj.city)
# obj.car()
# # print(obj.car())



# ========================== inheritance type 2 =====================================


# class Parent:
#     car = 'Wagon-R'

#     def home(self):
#         print("Home from parent")


#     def child(Parent):
#         car = "KIA"
#         print("home form child")


# obj = child()
# print(obj.car)
# obj.home()


# # ====================== inheritance  overriding ================================

# class Parent:
#     car = 'TATA'

#     def home(self):
#         print("This is parent class")

# class Child:
#     car = 'KIA'
#     def home(self):
#         print("This is child class")

# obj = Child()
# print(obj.car)

# obj.home()




# ====================== inheritance  to avoid method  overriding  we use super keyword================================

# class Parent:
#     car = 'TATA'

#     def home(self):
#         print("This is parent class")

# class Child(Parent):  # Inherit from Parent
#     car = 'KIA'
#     car2 = Parent.car

#     def home(self):
#        # print(super().car)        # Access Parent's car
#         super().home()            # Call Parent's home method
#         print("This is child class")

# obj = Child()
# print(obj.car)       # Prints 'KIA'
# obj.home()



# ============================ Multi - level ================================


# class GrandParent:
#     car = 'Nexon'

#     def home(self):
#         print("This is GrandParent class")

# class Parent:
#     bank = 'ICICI'

#     def land(self):
#         print("land from Parent")


# class Child( GrandParent,Parent):
#     pass


# obj = Child()
# print(obj.car,obj.bank)

# obj.land()
# obj.home()




# ============================ multiple inheritance =================================================
# scenerio is called Method Resolution order 
# based on Depth first Algorithm


#======================== with both def ==================================================

# class Father:
#     def home(self):
#         print("Home from fATHER class")
       

# class Mother:
#     def car(self):
#         print("Car from mother")

#     def home(self):
#         print("Home from mother")
#         Father.home(self)


# # class Child(Father , Mother):
# #     pass

# class Child(Father , Mother):
#     pass


# obj = Child()

# obj.car()
# obj.home()



#======================== 



# class Father:
#     def home(self):
#         print("Home from fATHER class")
#         Mother.home(self)


# class Mother:
#     def car(self):
#         print("Car from mother")

#     def home(self):
#         print("Home from mother")
#         # Father.home(self)


# # class Child(Father , Mother):
# #     pass

# class Child(Father , Mother):
#     pass


# obj = Child()

# obj.car()
# obj.home()





#============================Hierachical =====================================

# class Parent:
#     def car(self):
#         print("car from parent")

#     def home(self):
#         print("Home from Parent")


# class child1(Parent):
#     pass

# class child2(Parent):
#     pass

# obj = child1()
# obj = child2()

# obj.car()
# obj.home()


# #============================ Hybrid =====================================

# class Parent:
#     def home(self):
#         print("home from parent")

#     def car(self):
#         print("Car from parent")


# #child 1 class

# class child1(Parent):
#     def bank(self):
#         print("Bank from child1")

# #child 2 class

# class child2(Parent):
#     def land(self):
#         print("Land from child 2")

# #next child class

# class nextchild(child1,child2):
#     pass

# # obj = child1()
# # obj = child2()
# obj = nextchild()

# obj.home()
# obj.car()
# obj.bank()
# obj.land()

#================ to access first===================


#============================ Hybrid =====================================

class Parent:
    def home(self):
        print("home from parent")

    def car(self):
        print("Car from parent")


#child 1 class

class child1(Parent):
    def bank(self):
        print("Bank from child1")
        child2.land(self)

#child 2 class

class child2(Parent):
    def land(self):
        print("Land from child 2")

#next child class

class nextchild(child1,child2):
    pass

# obj = child1()
# obj = child2()
obj = nextchild()

obj.home()
obj.car()
obj.bank()
obj.land()


































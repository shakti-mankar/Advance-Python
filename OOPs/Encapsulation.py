# =======================access specifier / modifiers -----> which is python not supported ==============================
# 1. public variable method (x / add())


# class Parent:
#     bank = 'HDFC'
#     def add(self):
#         print("this add ")

# class Child(Parent):
#     pass

# obj = Child()

# print(obj.bank)
# obj.add


# 2. protected variable / method


class Parent:
    __bank ='HDFC'
    def __add(self):
        print("HEllo")


class Child(Parent):
    pass



obj = Parent()

# print(obj.__bank)

# obj.__add()

print(dir(Parent))

print(obj._Parent__bank)

obj._Parent__add()

# obj._Parent__bank()




# 1. Abstract class

#====================== syntax ===============


# from abc import ABC , abstractmethod

# class Calc(ABC):
#     def add(self,a,b):
#         print(a+b)

#     def sub(self,a,b):
#         print(a-b)

#     def multi(self,a,b):
#         print(a*b)

#     @abstractmethod
#     def div(self):
#         pass



# class Junior(Calc):
#     pass

# obj = Junior()


#================== to run ==============================

from abc import ABC , abstractmethod

class Calc(ABC):
    def add(self,a,b):
        print(a+b)

    def sub(self,a,b):
        print(a-b)

    def multi(self,a,b):
        print(a*b)

    @abstractmethod
    def div(self,a,b):
        print(a/b)



class Junior(Calc):
    def div(self,a,b):
        print(a/b)


obj = Junior()
obj.add(3,5)
obj.multi(2,3)
obj.sub(7,9)
obj.div(6,2)




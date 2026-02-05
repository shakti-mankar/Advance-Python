# # basic syntAX of recursion


# def fun_name(parameters):

#     # base case / terminating-point

#     if condition :

#         # recursive call
#         fun_name ( modified parameters  )


# fun_name( arguments )




#======================== WAP TO PRINT NATURAL NUMBER ========================================================

# def natural_num(n):

#     if n==0:
#         return
    
#     natural_num(n-1)
#     print(n)


# n = int(input("Enter a value:"))

# natural_num(n)


#======================== WAP EVEN =================================

# def natural_num(n):

#     if n==0:
#         return None
    
#     natural_num(n-1)

#     if n%2 ==0:

#         print(n)


# n = int(input("Enter a value:"))
# natural_num(n)


# #======================== WAP ODD =================================

# def natural_num(n):

#     if n==0:
#         return None
    
#     natural_num(n-1)

#     if n%2-1 ==0:

#         print(n)


# n = int(input("Enter a value:"))
# natural_num(n)



# #================== WAP SUM N NATURAL NUMBERS =================================


# def sum_natural_num(n):
#     if n == 0:
#         return 0
    

#     return n + sum_natural_num(n - 1)

# n = int(input("Enter a value: "))
# total = sum_natural_num(n)
# print("Total sum:", total)


# #================== WAP SUM  n EVEN NATURAL NUMBERS =================================


# def sum_natural_num(n):
#     if n == 0:
#         return 0
    

#     return 2*n + sum_natural_num(n - 1)

# n = int(input("Enter a value: "))
# total = sum_natural_num(n)
# print("Total sum:", total)




# #================== WAP SUM  n ODD NATURAL NUMBERS =================================


# def sum_natural_num(n):
#     if n == 1:
#         return 2*n-1
    
#     print(n)
    

#     return 2*n-1 + sum_natural_num(n - 1)

# n = int(input("Enter a value: "))
# total = sum_natural_num(n)
# print("Total sum of Even  numbers:", total)


# # #================== WAP multi ODD NATURAL NUMBERS =================================


# def sum_natural_num(n):
#     if n == 1:
#         return 1
    
#     print(n)
    

#     return n * sum_natural_num(n - 1)

# n = int(input("Enter a value: "))
# total = sum_natural_num(n)
# print(total)



# #================== WAP multi / FACTORIAL NATURAL NUMBERS =================================


def multi(n):
    if n == 1:
        return 1
    

    return n * multi(n - 1)

n = int(input("Enter a value: "))
res = multi(n)
print(res)







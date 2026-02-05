# x  = range(1000)

# #print(x)

# print(list(x))

#============ generator 

# x = range(1000)

# print(list(x))

# def generator_number(n):
#     i = 1
    
#     while i <=n:
#         yield i
#         i = i+1

    

# n = int(input("Enter a number:"))

# var = generator_number(n)

# print(var)

# ele1 = next(var)
# print(ele1)


# print("Hello")
# print("Wellcome")

# ele2 = next(var)
# print(ele2)




# print(var)

#print(list(var))   / / WILL not provide 



# # ========== in build function  iter ================

# l = list(range(1,10))

# x= iter(l)
# print(x)

# print(next(x))
# print("Hello")

# print(next(x))


# ========== in build function  iter ================

# l = list(range(1,10))

# x = iter(l)

# for i in x:
#     print(i)

# print(next(x))



# # ========== in build function  iter ================

# l = list(range(1,10))

# x = iter(l)

# for i in range(15):
#     print(next(x))



# ========= try and except ======

# exception handling 

# x = int(input("Enter any number:"))

# y = int(input("Enter any value:"))

# z = x/y 

# print(Z)      # //////  error 



# x = int(input("Enter any value:"))

# y = int(input("Enter any value:"))

# try:
#     z = x/y
#     print(x)

# except ZeroDivisionError:
#     print("Please enter non-zero value against y")




# ============  Exception Handling =====================

l = list(range(1,10))

x = iter(l)

for i in range(15):

    try:
        print(next(x))

    except:
        print("Iterator is empty")
        break

# def outer_fun(var):
#     def inner_fun(x,y):
#         x=x+5
#         y=y+5

#         var(x,y)

#     return inner_fun

# @outer_fun

# def add(p,q):
#     print(p+q)

# x = int(input("Enter number:"))

# y = int(input("Enter number:"))

# add(x,y)


# odd even code 



# def outer_fun(var):
#     def inner_fun(x):
#         var(x)

#         value = range(1,x+1,2)

#         return list(value)
        
        

#     return inner_fun

# @outer_fun

# def even(n):
#     x = range(2,n+1,2)

#     return list(x)

# n = int(input("Enter any value:"))

# res = even(n)
# print(res)




#====================== odd instead od even num ========================


# def outer_fun(var):
#     def inner_fun(x):
#         var(x)

#         value = range(1,x+1,2)

#         return list(value)
        
        

#     return inner_fun

# @outer_fun

# def even(n):
#     x = range(2,n+1,2)

#     return list(x)

# n = int(input("Enter any value:"))

# res = even(n)
# print(res)
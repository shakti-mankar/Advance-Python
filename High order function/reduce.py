#1 with initial

# import functools

# l = [1,2,3,4,5,6,7]

# def sum(x,y):
#     print(x,y)
#     return x+y

# res= functools.reduce(sum,,0)

# print(res)


#+==========================================================================
# 2 with out initial 

# import functools

# l = [1,2,3,4,5,6,7]

# def sum(x,y):
#     print(x,y)
#     return x+y

# res= functools.reduce(sum,l)

# print(res)



#3========================================================================
# max value

# import functools

# l=[1,12,4,3,4,56,78,54]

# def Max_digit(x,y):

#     if x>y:
#         return x
    
#     else : 
#         return y

# res = functools.reduce(Max_digit,l)

# print(res)




#4===============================================

import functools

l=[1,12,4,3,4,56,78,54]

def Min_digit(x,y):

    if x<y:
        return x
    
    else : 
        return y

res = functools.reduce(Min_digit,l)

print(res)






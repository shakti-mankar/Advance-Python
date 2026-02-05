# n = int(input("Enter a value:"))

# for i in range (n):
#     print(i)

# #+======== comprehension -: is a single line statement 

# 1. list 
# 2. dict
# 3. set


#========== lambda ===========

# x = lambda p,q : p+q 



# # ====================  comprehension ============================

# n = int(input("Enter a value:"))

# for i in range(n):
#     if i%2 == 0:
#         print("Even")

#     else : 
#         print("Odd")


#====================== even +=========================


# n = int(input("Enter a value:"))

# l  = [2*i for i in range(1,n+1)]  

# print(l)
# print(*l)



# #====================== Odd =========================

# n = int(input("Enter a value:"))

# # l = [2*i-1 for i in range(1,n+1)]

# # print(l)
# # print(*l)


# # ======================= Even  with if statement =============================================

# n =  int(input("Enter a value:"))

# print( [ i for i in range(1,n+1) if i%2 == 0 ] )





#=========================== Odd with if ===========================

# n = int(input("Enter a value:"))

# print( [ i for i in range(1,n+1) if i%2-1 == 0  ] )





#=========================  Even with if else ============================================

# n = int(input("Enter a value:"))

# print( [ ( 'Even' if i%2==0 else 'Odd' ) for i in range(1,n+1) ] )



#===================== Even with if else in single value =========================================

# n = int(input("Enter a value:"))

# print( [ 'Even' if n%2==0 else 'Odd' ] )



#===================== Even with if else in single value =========================================

# n = int(input("Enter a value:"))

# print( ['Even' ,i] if i%2==0 else 'Odd'  )





#=================== Even in loop with dict ==============================

# n = int(input("Enter a value:"))

# print( { i: i**2 for i in range(1,n) } )



# #+============================= Even in loop with if in set ====================================================

# n = int(input("Enter a value:"))

# print( { i**2 for i in range(1,n) if i%2==0   } )



#+============================= Even in loop with if in tuple ====================================================

n = int(input("Enter a value:"))



print( tuple ( i**2 for i in range(1,n) if i%2==0 ) )


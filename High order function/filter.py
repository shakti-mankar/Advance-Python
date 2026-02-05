# first division using filter()

# s = [50,60,70,65,40,30,90]

# def first_division(n):
#     if n>=60:
#         return n
    

# print(list(filter(first_division,s)))




#==================================================================================
#Even number

# x = eval(input("Enter any values:"))

# def even(n):
#     if n % 2 ==0:
#         return n
    

# print(list(filter(even,x)))

#==========================================================================
#Odd number

# x = eval(input("Enter any values:"))

# def Odd(n):
#     if n%2 !=0:
#         return n
    
# print(tuple(filter(Odd,x)))


#=================================================================================================


# vovel using function and print 


# s = input("Enter any string:")

# def Vovel(n):
#     if n in ('a','e','i','o','u','A','E','I','O','U'):
#         return n
    

# res= list(filter(Vovel,s))

# print(''.join(res))



# without function 

# s = input("Enter string:")
# s1 = ''

# for i in s:
#     if i in ('a','e','i','o','u','A','E','I','O','U'):
#         s1=''.join([s1,i])

# print(s1)


# with vovel and consolent 

s = input("Enter string:")

s1 = ''
v=('a','e','i','o','u','A','E','I','O','U')
c = 0

for i in s :
    if i in v:
        v=v+1

    elif i=='':
        pass

    else:
        c=c+1



# with lower  vovel and consolent 

s = lower(input("Enter string:"))

s1 = ''
v=('a','e','i','o','u')
c = 0

for i in s :
    if i in v:
        v=v+1

    elif i=='':
        pass

    else:
        c=c+1

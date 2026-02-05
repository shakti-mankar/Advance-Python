# x = lambda p,q,r : p+q+r

# print(x(10,20,30))

#+=================================================


# x = lambda p,q,r : return print(p+q+r)

# x(10,20,30)


#======================= if else ===================================

# x = lambda p,q: p  if p>q else q

# print(x(10,20))



#======================= list using map  printing ===================================

# l = [1,2,3,4,5]

# print(list(map(lambda n : n*n , l)))






#======================= even odd using map  printing ===================================

# l = [1,2,3,4,5]

# print(list(map( lambda n : 'even' if n%2 == 0 else 'odd' , l   )))



# #======================= even number using filter  printing ===================================

# l = [1,2,3,4,5]

# print(list(map( lambda n : n if n%2 == 0 else None , l )))



# #======================= ODD number  using filter printing ===================================

# l = [1,2,3,4,5]

# print(list(map( lambda n : n if n%2 != 0 else None , l )))






#=======================   using filter printing ===================================


# from functools import reduce

# l = [1,2,3,4,5]

# print(reduce (lambda x,y : x+y , l )) 

# print(reduce(lambda x,y : x*y , l))


# print (reduce( lambda x,y : x if x>y else y , l))



# #=======================   second largest number using lambda and reduce  printing ===================================

# from functools import reduce

# l = [1,2,3,4,5]

# max = reduce (lambda x,y : x if x>y else y , l )

# l.remove(max)

# sl = print(reduce( lambda x,y : x if x>y else y , l))




# #=======================  dynamic largest number using lambda and reduce  printing ===================================

# from functools import reduce

# l = [1,2,3,4,5,6,7]

# n = int(input("Enter which largest number you want: "))

# if n<= len(l):
#     for _ in range(n):
#         x = reduce( lambda x,y : x if x>y else y , l )
#         l.remove(x)

#     print(f' {n} maximum digit of {x} ')

# else:
#     print("Please enter valid number!!!!")






#=======================  dynamic largest number using lambda and reduce  printing ===================================

from functools import reduce

l = [1,2,3,4,5,6,7]

n = int(input("Enter which largest number you want: "))

if n<= len(l):
    for _ in range(n):
        x = reduce( lambda x,y : x if x<y else y , l )
        l.remove(x)

    print(f' {n} Lowest digit in {l} ')

else:
    print("Please enter valid number!!!!")
# q1 

# l = [1,2,3,4,5,6]

# def square(n):
#     return(n*n)

# res = map(square,l)
# print(res)

# print(tuple(res))

# print(list(res))


# without HOF

# l = [1,2,3,4,5,6]

# l1=[]


# for i in l:
#     l1.append(i*i)

# print(l1)


# another method

# l = [1,2,3,4,5,6]

# x=0

# for i in l:
#     l[x]=i*i
#     x=x+1

# print(l)


# q2

# l3 = [4,5]
# l =[1,2,3,4,5]
# l2 = [3,4,5,6]

# def add(x,y,z):
#     return x+y+z

# res = map(add,l3,l,l2)

# print(res)

# print(tuple(res))


#Q3

l1,l2,l3=[1,2,3,4],[5,6,7,8],[9,10,11,12]

def add(x,y,z):
    return x+y+z


print(list(map(add,l1,l2,l3)))



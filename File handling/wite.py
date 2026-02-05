# f = open("a1.txt" , 'a+') 

# data = "This is python class"

# f.write(data)
# f.close()


# #+========================================================================

# data1 = "This is pyhton and django  class \n"
  
# f.write(data1)
# f.close()


#+========================================================================

# data2 = "this is java class"

# f.write(data2)
# f.close()





#+========================================================================

# error 
# data = "This is pyhton class"
# data1 = "This is java class"
# data2 = "This is django class"

# f.writelines(data,data1,data2)
# f.close



# should be in list or tuple
# data = "This is pyhton class "
# data1 = "This is java class "
# data2 = "This is django class"

# f.writelines([data,data1,data2])
# f.close






# New line 
# data = "\n This is pyhton class \n "
# data1 = "This is java class \n"
# data2 = "This is django class\n"

# f.writelines([data,data1,data2])
# f.close






#=========================== READ mode 'a+' ================================================================

f = open("a1.txt" , 'r+')



# read 
# data = f.read()

# print(data)
# f.close



# empty list
# data = f.read()

# print(data)
 
# data1 = f.read()

# print('data1 : ', data1)





# read n 

# data  = f.read(10)

# print(data)
# data1 = f.read(15)

# print(data1)




# # read for one line 

# data = f.readline()
# print(data)

# f.close()



# read for one line  with \n

# data = f.readlines()
# print(data)

# f.close()


# with open to remove f.close

# diff. b/w oopen()  and with open()

# with open('a1.txt' , 'a+' ) as f :
#     data = 'python'
#     f.write(data)
#     print(f.closed)

# print(f.closed)



#========================== CURSOR POSITION ==============================================

#1> tell () :- it shows current position of cursor


# a+ mode
# with open('a1.txt' , 'a+') as f:
#     print(f.tell())


# # with r+ mode    output 0 
# with open('a1.txt' , 'r+') as f:
#     print(f.tell())

# with r+ mode    output 0 
# with open('a1.txt' , 'r+') as f:
    # print(f.tell())
    # data = f.read(10)
    # print(data)
    # print(f.tell())








# #===================seek () =====================================================================

# with open ('n1.txt' , 'ab+') as f:

#     print(f.tell())
#     data = b'This is pyhton class'

#     f.write(data)
#     print(f.tell())

#     data1 = f.read()
#     print(data1)

#     f.seek(0,0)
#     print(f.tell())


#     data2 = f.read(20)
#     print(data2)
#     print(f.tell())



#+============================ new file ==========================================

# with open ('n1.txt' , 'rb+') as f:
#     print(f.tell())

#     f.read(10)
#     print(f.tell())

#     f.seek(-5,1)
#     print(f.tell())


    


#=======================  OPENING WORD FILE USING SEEK=========

with open ('PY.docx' , 'rb+') as f:
    print(f.tell()) 

    data10 = f.read(10)
    print(data10)


    print(f.tell())


    f.seek(-5,1)
    print(f.tell())


    f.seek(10,1)
    print(f.tell())

    data5 = f.read(5)
    print(data5)
    print(f.tell())

    f.seek(-5,2)
    data5 = f.read()
    print(data5)


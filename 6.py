#a=[1,2,3,4,5,6,7,8,9]
#a[::2]=10,20,30,40,50,60
#print(a)
## there is a mistake in the above code, it should be a[::2]=[10,20,30,40,50] and this will replace the elements at even indices of the list 'a' with the new values provided in the list on the right side of the assignment.  

#a=[1,2,3,4,5]
#print(a[3:0:-1]) 
 ## this will print the elements of the list 'a' in reverse order starting from index 3 to index 1 (not including index 0). The output will be [4, 3, 2].

#def func(value,values):
 #   var=1
  #  values[0]=44
#t=3
#v=[1,2,3]
#func(t,v)
#print(t,v[0])   


# arr=[[1,2,3,4],
#      [4,5,6,7],
#      [8,9,10,11],
#      [12,13,14,15]]
# for i in range(0,4):
#     print(arr[i].pop())
#     ## this code will print the last element of each sublist in the 2D list 'arr'. The output will be:4,7,11,15. The pop() method removes and returns the last element of the list.

# def f(i, values=[]):
#     values.append(i)
#     print(values)

# f(1)
# f(2)
# f(3)

# arr=[1,2,3,4,5,6]
# for i in range(1, 6):
#     arr[i-1]=arr[i]
# for i in range(0, 6):
#     print(arr[i],end=" ")
#this code will shift the elements of the list 'arr' to the left by one position. The first loop assigns each element to the previous index, effectively overwriting the first element with the second, the second with the third, and so on. The last element remains unchanged. The second loop prints the modified list. The output will be: 2 3 4 5 6 6.

# a={(1,2):1,(2,3):2,(4,5):3}
# print(a[4,5])
#this code will raise a KeyError because the key (4,5) is not present in the dictionary 'a'. The correct way to access the value associated with the key (4,5) would be to use a.get((4,5)) which would return None if the key is not found.

# a={'a':1,'b':2,'c':3}
# print(a['a','b'])
# this code will raise a KeyError because the key ('a','b') is not present in the dictionary 'a'. The correct way to access the value associated with the key 'a' would be to use a['a'] which would return 1.  


# fruit = {}
# def addone(index):
#     if index in fruit:
#         fruit[index] += 1
#     else:
#         fruit[index] = 1

# addone('Apple')
# addone('banana')    
# addone('apple')
# print(len(fruit))        /
#this code will create a dictionary 'fruit' and define a function 'addone' that increments the count of a fruit in the dictionary. However, since 'Apple' and 'apple' are treated as different keys due to case sensitivity, the final length of the dictionary will be 3, as it contains three unique keys: 'Apple', 'banana', and 'apple'.

# arr={}
# arr[1]=1
# arr['1']=2
# arr[1]+=1
# print(arr)
# sum=0
# for k in arr:
#     sum+=arr[k]
# print(sum) 
# this code will create a dictionary 'arr' and add three key-value pairs to it. The keys are 1 (an integer), '1' (a string), and 1 (an integer). Since the key 1 is already present in the dictionary, the value associated with it will be incremented by 1, resulting in a final value of 2 for that key. The final dictionary will have two unique keys: 1 (with value 2) and '1' (with value 2). The sum of the values in the dictionary will be 4 (2 + 2).   

# my_dict={}
# my_dict[1]=1
# my_dict['1']=2  
# my_dict[1.0]=4
# print(my_dict)

# sum=0
# for k in my_dict:
#     sum+=my_dict[k]
# print(sum)    
#this code will create a dictionary 'my_dict' and add three key-value pairs to it. The keys are 1 (an integer), '1' (a string), and 1.0 (a float). Since 1 and 1.0 are considered the same key in Python dictionaries, the value associated with the key 1 will be updated to 4. The final dictionary will have two unique keys: 1 (with value 4) and '1' (with value 2). The sum of the values in the dictionary will be 6 (4 + 2).


# my_dict={}
# my_dict[(1,2,4)]=8
# my_dict[(4,2,1)]=10
# my_dict[(1,2)]=12
# sum=0
# for k in my_dict:
#     sum+=my_dict[k] 
    
# print(sum)    
# print(my_dict)
#this code will create a dictionary 'my_dict' and add three key-value pairs to it. The keys are tuples (1,2,4), (4,2,1), and (1,2). Each tuple is treated as a unique key in the dictionary. The final dictionary will have three unique keys with their corresponding values: (1,2,4): 8, (4,2,1): 10, and (1,2): 12. The sum of the values in the dictionary will be 30 (8 + 10 + 12). The output will be:


# dict={'c':97, 'a':96, 'b':98}
# for _ in sorted(dict):
#     print(dict[_])
#this code will create a dictionary 'dict' with three key-value pairs. The keys are 'c', 'a', and 'b', and their corresponding values are 97, 96, and 98. The sorted() function is used to sort the keys of the dictionary in ascending order. The for loop iterates over the sorted keys and prints the values associated with each key. The output will be:96

# var=23
# pi=3.14
# name="John"
# status=True
# print(id(var))
# print(id(pi))
# print(id(name))
# print(id(status))
#id function use to get the unique identifier for each object in memory. The output will be the memory addresses of the variables 'var', 'pi', 'name', and 'status'.

'''id differecnce between mutable and immutable objects'''
# math=50
# chem=50
# phy=50
# eng=60
# print(id(math))
# print(id(chem))
# print(id(phy))
# print(id(eng))

'''typecasting'''
### INTGER
##int used to convertin integer
## we can not convert complex value into integer
## can not convert float value into integer
# print(int(3.14))
# print(int(10+5j))
# print(int(True))
# print(int(False))
# print(int("4.2"))
# print(int("4"))

### FLOAT
#we can not convert complex value into float


# print(float(3))
# #print(float(50+2j))
# print(float(True))
# print(float(False))
# print(float("4.2"))
# print(float("4"))
# print(float("4.22"))
# #print(float("name"))


### COMPLEX
# we can convert integer, float, boolean and string into complex value

# print(complex(3))
# print(complex(12.5))
# print(complex(True))
# print(complex(False))
# print(complex("4.2"))
# print(complex("4"))
# #print(complex("name"))
# print(complex(5,-3))
# print(complex(True,False))

# rstrip()==== to remove space at right hand side of the string
# lstrip()==== to remove space at left hand side of the string  
# strip()==== to remove space at both side of the string

# programming=input("Enter your favourite programming name:")
# p_name=programming.strip()
# if p_name=='Python':
#     print(p_name)
# elif p_name=='Java':
#     print(p_name)   
# elif p_name=="cpp":
#     print(p_name)  
# else:
#     print("Wrong programming name")       
#this code will prompt the user to enter their favorite programming language. The input is stripped of any leading or trailing whitespace using the strip() method. The program then checks if the stripped input matches 'Python', 'Java', or 'cpp' and prints the corresponding name. If the input does not match any of these options, it prints "Wrong programming name".


# x=['a','b','c']
# y=['a','b','c']
# z=[1,2,3,4]
# print(x==y)
# print(x==2)
# print(x != z)

# for i in range(1, 11):
#  print(i*2,'  ',i*3,'  ',i*4,'  ',i*5,'  ',i*6,'  ',i*7,'  ',i*8,'  ',i*9,'  ',i*10)

# print() 
96
85
74
# for j in range(11,21):
#  print(j*11,'  ',j*12,'  ',j*13,'  ',j*14,'  ',j*15,'  ',j*16,'  ',j*17,'  ',j*18,'  ',j*19,'  ',j*20)
# print() 

# for i in range(1,11,2):
#     print(i)


a=int(input("Enter a marks:"))
b=int(input("Enter a marks:"))
c=int(input("Enter a marks:"))
total = a+b+c
percent=total/3.0

print(total)
print(percent)



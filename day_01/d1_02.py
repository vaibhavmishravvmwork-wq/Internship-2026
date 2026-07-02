
# List ____________________________________________________
# lst = []
# print(type(lst))
# lst = [1,2,3,4,5]
# print(lst)
# Heterogeneous
# lst = [10,False,3.14,'Hello']
# print(lst)
# nested list
# lst =[1,2,'',[1,2],[3,4]]
# print(lst)

# Accessing Elements of list
# lst = [1,2,3,4,5,6,7,8,9]
# print(lst[0]) # using indexing
# print(lst[10]) # IndexError: list index out of range

# print('helo'[10]) # string index out of range
# print(lst[19:]) # using slicing 

# Updation
# lst[2] = 400
# lst[-1]= 1234
# print(lst)

# concatenation
# l1 = [1,2,3]
# l2 = [4,5,6]
# print(l1 + l2)

# replication
# print(l1*10)

# l = [1,2,3]
# print(l)
# l.append(4)
# print(l)
# l.insert(0,100)
# print(l)
# l.remove(100)
# print(l)
# l.remove() # TypeError: list.remove() takes exactly one argument (0 given)

# print(l.pop())
# print(l.pop())
# print(l.pop())
# print(l.pop())
# print(l.pop()) # IndexError: pop from empty list

# print(l.pop(2))     
# print(l.pop(9)) # IndexError: pop index out of range
# print(l)

# l.clear()
# print(l)

# l1 = [1,2,3]
# l2 = l1
# l1.pop(0)
# l2.append(123000)
# print(l1,l2)

# l3 = [1,2,3]
# l4 = l3.copy()
# l3.pop(0)
# l4.append(4000)
# print(l3,l4)

'''
BUILT IN METHODS OF DATA TYPES
'''

# List Built In Methods _________________________________________________________________  
# lst = [1,2,3,4,5,6,7]
# print("Original List : ",lst)
# print("Length of List : ",len(lst))
# l = list((143,4567,5,45,125,54))
# print(l, type(l))
# print(l.index(4567))
# l.index(90) # ValueError: list.index(x): x not in list
# lst.append(20)
# lst.append(20.98762)
# lst.append(True)
# lst.append("Hello")
# lst.append(20+19j)
# lst.append({10,20,30,40,50})
# lst.append((1,23,5,2,5))
# lst.append([213,35,13,5,35,12])
# lst.append({'Hello':263,'Bye':172})
# print(lst)
# lst.extend(20) # TypeError: 'int' object is not iterable
# lst.extend(20.98762) # Not iterable
# lst.extend(True) # Not iterable
# lst.extend("Hello")
# lst.extend(20+19j) # Not iterable
# lst.extend({10,20,30,40,50})
# lst.extend((1,23,5,2,5))
# lst.extend([213,35,13,5,35,12])
# lst.extend({'Hello':263,'Bye':172})
# print(lst)
# lst.insert(0,20)
# lst.insert(0,20.98762)
# lst.insert(0,True)
# lst.insert(0,"Hello")
# lst.insert(0,20+19j)
# lst.insert(0,{10,20,30,40,50})
# lst.insert(0,(1,23,5,2,5))
# lst.insert(0,[213,35,13,5,35,12])
# lst.insert(0,{'Hello':263,'Bye':172})
# print(lst)
# lst.pop() 
# lst.clear()
# print(lst)
# print(lst.count(1)) # Its returning 2 because its counting True as 1
# lst.reverse()
# l = [21,456,432,1324,65,45,2,1,6,2,4,489,5642,2,4,2,65]
# l.sort()
# print(l)
# l.sort(reverse=True)
# print(l)
# print(sorted(l,reverse=True))
# print(min(l))
# print(max(l))
# print(sum(l))


# Tuple Built in Methods ______________________________________________________________________
# tup = (1,45,2,53,4,2,34)
# tup = (1,[1,2,4],(26,True,"Bye"),{"Hello":1234},{1,2,3,4})
# print("Original : ",tup)
# print(min(tup))
# print(max(tup))
# print(sum(tup))
# print(sorted(tup))
# print("Index of element 53 in original tuple : ",tup.index(53))
# print(tup.count(2))


# String Built In Methods ____________________________________________________________________
# s = "     Hello World!! , This is a sample string for practicing list built in methods    "
# print(len(s))
# print(s.capitalize())
# print(s.title())
# print(s.lower())
# print(s.upper())
# print(s.count('a'))
# print(s.find('World'))
# print(s.index("World"))
# print(s.isalnum())
# print(s.isalpha())
# print(s.isdigit())
# print(s.isspace())
# print(s.islower())
# print(s.isupper())
# print(s.istitle())
# print(s.lstrip())
# print(s.rstrip())
# print(s.strip())
# print(s.replace('a','@'))
# print(s.startswith(' '))
# print(s.endswith('Bye'))
# print(s.partition('sample'))
# print(s.split(' '))
# print(s.swapcase())
# print('####'.join(['1','2','3','4']))

# Dictionary Built In Methods _________________________________________________________________
# d = {'a':1,'b':2,'c':3,'d':4}
# import json 
# print(json.dumps(d,indent=5))
# print(d)
# print(len(d))
# print(d.items())
# print(d.keys())
# print(d.values())
# print(dict.fromkeys([1,2,3,4,5,6,7],"This is the common value for all the keys"))
# d['new'] = 123
# print(d)
# print(d.setdefault('d',12))
# print(d.pop('new'))
# print(d)

# print(d.popitem())

# print(d.copy())
# d.update({'d':40,'c':600,'h':123})
# print(d)


# Set Built in Methods _____________________________________________________________________
# s = {1,2,3,4,5}
# s2 = {3,4,5,6,7}
# s.add(6)
# s.clear()
# print(s.difference(s2))
# print(s2.difference(s))
# s2.discard(7)
# s.difference_update(s2)
# print(s)
# print(s2)
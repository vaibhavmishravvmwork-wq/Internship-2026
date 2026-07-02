# print("Hello World")


# bool ________________
# b = True 
# print(type(b))
# a = True
# # a = False
# # b = False 
# b = True 
# print(a+b) 


# String ______________________
# s1 = "VaibhavMishra"
# print(type(s1))
# print(s1)
# print("String : ",s1)
# print("First Name : ",s1[0:7])
# print("Last Name : ",s1[7:])


# Type Casting _________________________
# int() 
# print(int(122.253))
# print(int('a')) # invalid literal
# print(int('123'))
# print(int(5+3j)) # int() argument must be a string or a real number, not 'complex'
# print(int(True))
# print(int(False))

# float()
# print(float(10)) # 10.0
# print(float(5+8j)) # float() argument must be a string or a real number, not 'complex'
# print(float(True)) # 1.0
# print(float(False)) # 0.0
# print(float('100')) 

# complex()
# Type 1
# x = 10
# print(complex(x)) # (10+0j)
# print(complex(True)) # (1+0j)
# print(complex(False)) # 0j
# print(complex('10.5')) # (10.5+0j)
# print(complex('ten')) # ERROR : complex() arg is a malformed string
# Type 2
# print(complex(10,5))
# print(complex(True,True))
# print(complex(False,False))
# print(complex(10.5,20.03))
# print(complex())

# bool()
# print(bool(0)) # False
# print(bool("False")) # True
# print(bool(0.0)) # False
# print(bool("")) # False
# print(bool(0+0j)) # False
# print(bool(-20))


# Bool
# x int
print(bool(0))
print(bool(12))
# x float
print()
print(bool(0.0))
print(bool(12.624))
# x complex
print()
print(bool(0 + 0j))
print(bool(1 + 0j))
print(bool(0 + 1j))
# x string 
print()
print(bool(""))
print(bool("hello"))
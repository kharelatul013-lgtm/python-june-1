# type casting or type conversion 
a = "123"
print(type(a))

b = int(a)
print(type(b))

data = "hello"
print(type(data))
#print(int(data))

a = 500
print(type(a))
b = str(a)

print(type(b))

#type validation
a = 100.5
print(isinstance(a,int))

a = "hello"
print(isinstance(a,str))

# operator
# + - * / **,// %

a = 10
b = 2
print(a+b)
print(a-b)
print(a*b)
print(a**10)
print(a/b)

# string
a = "hello"
b = "world"
print(a+" "+b)

print(a*10)

# comparision
a = 5
b = 3

print(a==b)
print(a!=b)
print(a>b)
print(a<b)
print(a>=b)
print(a<=b)

age = 20
citizen = True
print(age >= 18 and citizen)   # true


is_weekend = False
is_holiday = True 
print(is_weekend or is_holiday)   #true 

logged_in = True
logged_in + False
print(not logged_in)   #true
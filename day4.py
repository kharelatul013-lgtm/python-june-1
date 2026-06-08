# list

a =[1,23,4,5]  #list
print(type(a))
print(a)
a = []
print(type(a))



data = ['hello','test','brodeay']
print(data)
print(len(data))


print(data[0])
print(data[-1])
print(data[2])
#print (data[3]) => index out of range error
# -3 to 2

data =[1,2,3,"hello","test",1.0,True,None]

print(data)

#slicing
print(data[1:5])
print(data[:5])
print(data[2:])
print(data[:])

#method of adding items in lists
#append
data = [1,2,3,4,5]
data.append(8)
print(data)

data = []
data.append(2)
data.append(1)
print(data)

#insert
data = [1,2,3,4,8]
data.insert(1,"insert")
data.insert(1,1.5)
data.insert(100,500)
print(data)

#extend
a = [1,2,3,4]
b = [5,6,7,8]
b.extend(a)
a.extend(b)
print(a)

#concat (+)

a = [1,2,3,4]
b = [5,6,7,8]
c = b+a
print(c)
print(a,b)

#delete
print("list remove---------\n")
data = [1,2,3,4,5,6,7,8,9]
del data[0]
print(data)


#remove
data = [1,2,3,4,5,6,7,8,9]
data.remove(1)
data.remove(1)
print(data)

#pop
data = (3,4,5,6,7,8,9,1,2,3,"hello")
data.pop()
data.pop(5)
print(data)

#clear
data = (3,4,5,6,7,8,9,1,2,3,"hello") 
data.clear()
print(data)


# this is new line 

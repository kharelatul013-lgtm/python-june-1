#if condition 
if (2!=3):
    print("sda")
    print("")
    a = 10
    print(a)    

if(2!=6):
    print("from inside the if condition")
else:
    print("this is else condition")   

if True:
    print("only if condition") 

print("this is outside of if condition")

marks = 90
if(marks>80):
    print("Distinction")

elif (marks>60 and marks<80):
    print("first division")

elif ("marks>50 and maeks<60"):
    print("second division")

else:
    print("fail")

if(1==1):
    print("if conditon")
elif(2==2):
    print("elif condition")
else:
    print("else")

marks = 90
if(marks>80):
    print("Distinction")
    if (marks ==80):
        print("lucky")
    elif marks == 100:
        print("topper")

elif (marks>60 and marks<80):
    if (1==1):
        print("this is true")
    print("first division")

elif ("marks>50 and maeks<60"):
    print("second division")

else:
    print("fail")

purchase = 100
is_member = True 
is_coupon = True 
if(purchase>=100):
    if (is_member):
        print("member")
        if is_coupon:
            print("20% discount")
        else:
            print("10% discount")
    else:
        if is_coupon:
            print("5% discount")
        else:
            print("No discount")


# if condition
gender = "m"
if gender == "m":
    print("male")
else:
    print("female")

data = "male" if gender == "m" else "female"
print(data)


a,b = 1,10
print(a)
print(b)

data = "BroaDway"
print(data.upper())
print(data.lower())
print(data.title())

data = "123"
print(data.isdigit())

data = "hello" 
print(data.isalpha())

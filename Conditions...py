#conditions
#if codition by using comparision operators
#<,>,<=,>=,!=,==
'''a=4
b=8
if a<b:
    print("true")'''
'''a=4
b=8
if a>b:
    print("true")'''

'''a=5
b=9
if a<=b:
    print("true")'''

'''a=6
b=10
if a>=b:
    print("true")'''

'''a=4
b=8
if a!=b:
    print("not equal")'''

'''a=8
b=8
if a==b:
    print("true")'''

'''a=4
b=8
if a!=b:
    print("not equal")'''

'''a=int(input("a value"))
b=int(input("b value"))
if a<b:
    print("less")'''

'''a=int(input("a value"))
if a>7:
    print("greater")'''


'''a="python"
if a=="python":
    print("equal")'''

'''a="python"
if a=="python":
    print("equal")'''


'''a="python"
if a!="python":
    print("equal")'''

'''a=input("data")
if a=="python":
    print("equal")'''

#if- condition by using logical opeators
#and,or,not
'''a=7
b=9
if a<b and b>a:
    print("true")'''

'''a=7
b=9
if a<=b and b>=a:
    print("true")'''


'''a=5
b=10
if a!=b and b==a:
    print("true")'''


'''a=9
b=12
if a<b or b>a:
    print("true")'''

'''a=11
b=13
if a<=b or b>=a:
    print("true")'''

'''a=7
b=9
if a!=b or b==a:
    print("true")'''


'''a=4
b=8
if not a<b:
    print("less")'''


'''a=4
b=8
if not a<b and b>a:
    print("less")'''

'''a=int(input("a value"))
b=int(input("b value"))
if a<b and b>a:
    print("less")'''

'''a=input("data")
if a=="pranathi" or a=="priya":
    print("true")'''


#if- condition by using identity operator
#is,is not
'''a=6
if type(a) is int:
    print("it is int")'''


'''a=6
if type(a)is not list:
    print("it is not")'''

'''a=int(input("a value"))
if type(a) is int:
    print("true")'''


'''a=4.8
if type(a) is float:
    print("it is float")'''

'''a=float(input("a value"))
if type(a) is float:
    print("true")'''


#if- condition by using membership  operators
#in, not in

'''a=[10,20,30,40,50,60]
if 60 in a:
    print("true")'''


'''a=[10,20,30,40,50,60]
if 60 not in a:
    print("true")'''


'''a=[10,20,30,40,60]
if 70 not in a:
    print("true")'''

'''a=int(input("a value"))
if 40 in a:
    print("true")'''#error

'''a=[2,3,4,5,6,7,8]
b=int(input("a value"))
if b in a:
    print("true")'''

'''a=["c","c++","java","python"]
b=input("data")
if b in a:
    print("true")'''

#if-elseconditions by using comparision operator
'''a=3
b=6
if a<b:
    print("less")
else:
    print("true")'''

'''a=3
b=6
if a>b:
    print("less")
else:
    print("true")'''

#if else conditions by using logical  operator

'''a=2
b=5
if a<b and b>a:
    print("true")
else:
    print("false")'''

'''a=5
b=7
if a<b or b>a:
    print("true")
else:
    print("false")'''

#if else using identity operator
'''a=6
if type(a) is int:
    print("it is int")'''


'''a=int(input("a value"))
if type(a) is int:
    print("true")
else:
    print("false")'''
# if else using membership operator

'''a=[10,20,30,40,50,60]
if 60 in a:
    print("true")
else:
    print("false")'''


#if-elif-else
'''a=4
b=8
if a<b:
    print("less")
elif b>a:
    print("greater")
else:
    print("true")'''


'''a=4
b=8
if a==b:
    print("less")
elif b<a:
    print("greater")
else:
    print("true")'''

'''a=4
b=8
if a<b:
    print("less")
elif b>a:
    print("greater")
elif a==b:
    print("equal")
else:
    print("true")'''


#logical
'''a=2
b=5
if a<b and b>a:
    print("true")
elif a!=b:
    print("not equal")
else:
    print("false")'''

#identity
'''a=6
if type(a) is int:
    print("it is int")
elif type(a) is not int:
    print("it is not int")
else:
    print("true")'''


#membership
'''a=[10,20,30,40,50,60]
if 60 in a:
    print("true")
elif 20 in a:
    print("true")
else:
    print("false")'''

#multiple -if
'''a=8
b=10
if a<b:
    print("less")
if b>a:
    print("greater")
if a!=b:
    print("not equal")'''

'''a=8
b=10
if a==b:
    print("less")
if b>a:
    print("greater")
if a!=b:
    print("not equal")'''

#logical
'''a=2
b=5
if a<b and b>a:
    print("true")
if a!=b:
    print("not equal")
if a>=b:
    print("false")'''

#identity
'''a=9
if type(a) is int:
    print("it is int")
if type(a) is not int:
    print("it is not int")
if  type(a) is int :
    print("true")'''

# multipleif  - membership

'''a=[10,20,30,40,50,60]
if 60 in a:
    print("true")
if 20 in a:
    print("true")'''

#nested-if conditions
'''a=5
b=10
if a<b:
    print("less")
    if b>a:
        print("greater")'''

'''a=5
b=10
if a==b:
    print("less")
    if b>a:
        print("greater")'''
'''a=5
b=10
if a<b:
    print("less")
    if b==a:
       print("greater")'''
'''a=5
b=10
if a<b:
    print("less")
    if b==a:
       print("greater")
    else:
        print("true")'''

'''a=9
b=11
if a>b:
    print("less")
    if b>a:
        print("greater")
else:
    print("true")'''

'''a=5
b=10
if a>b:
    print("less")
    if b==a:
        print("greater")
    else:
        print("true")
else:
    print("false")'''

'''a=5
b=10
if a<b:
    print("less")
    if b==a:
        print("greater")
    elif a!=b:
            print("not equal")'''


'''a=20
b=+18
if a>b:
    print("they are eligible for vote")
else:
    print("they are eligible for vote")'''


#voting
'''age=int(input("enter the age"))
if age>=18:
    print("eligible for vote")
else:
    print("not eligible for vote")'''

#even or odd

'''num=int(input("enter the number"))
if num%2==0:
    print("it is even")
else:
    print("it is odd")'''

#leap year
'''year=int(input("Enter year:"))
if year%4==0:
    print(year,"is a leap year")
else:
    print(year,"is not a leap year")'''

#vowel or consonant
'''vowels=["a","e","i","o","u"]
a=input("Enter a character: ").lower()
if a in vowels:
    print(a,"is a vowel")
else:
    print(a,"is a consonant")'''

#guest code
'''name=input("enter the name")
if name=="pooja":
    print("welcome",name)
else:
    print("welcome",guest)'''

#multiple users
'''names=["bhavya","bunny","sindhu","pranathi","nandhu"]
name=input("enter the name")
if name in names:
    print("welcome",name)
else:
    print("welcome guest")'''

#social media login  nested if
'''username=input("Enter username:")
password=input("Enter password:")
if username=="admin":
   if password=="1234":
       print("Login successful")
   if password!="1234":
        print("Invalid credentials")'''

#if else
'''username=input("Enter username: ")
password=input("Enter password: ")
if username=="admin"  and password=="1234":
    print("Login Successful")
else:
    print("Invalid credentials")'''

#if elif else
'''cake=int(input("Enter cake price  "))
if cake==1200:
    print("redvelwet cake")
elif cake==1000:
    print("chocolate cake ")
elif cake==800:
    print("almond cake ")
elif cake==600:
    print("butterscotch")
elif cake==400:
    print("normal cake")
else:
    print("sorry cake is not available")'''

'''a=input("Enter pizza name : ")
if a=="bbq pizza":
    print(1000)
elif a=="crispy chicken pizza":
    print(800)
elif a=="panner pizza":
    print(600)
elif a=="corn pizza":
    print(400)
elif a=="french fires":
    print(100)'''





    





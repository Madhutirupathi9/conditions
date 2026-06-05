'''a=10
b=20
print(a+b)'''

'''a=3
b=4
c=a+b
print(c)'''

#print(7+9)

#run_time input()

'''a=int(input("enter the a value"))
b=int(input("enter the b value"))
print(a+b)'''

'''a=float(input("enter the a value"))
b=float(input("enter the b value"))
print(a+b)'''

'''a=float(input("enter the a value"))
b=float(input("enter the b value"))
print(a+b)'''

'''fname=input("first name")
lname=input("last name")
print((fname+" "+lname).title())'''

'''city=input("city name")
print("city is",city)'''

'''a=complex(input("data1"))
b=complex(input("data2"))
print(a+b)'''

'''a=bool(input("data1"))
b=bool(input("data2"))
c=bool(input("data3"))
print(a+b+c)'''

'''a=int(input("a value"))
b=int(input("b value"))
option=int(input("choose the option 1.add 2.sub 3.mul"))
print(a-b)
print(a*b)'''

'''a=int(input("a value"))
b=int(input("b value"))
option=int(input(choose the option
                 1.add
                 2.sub
                 3.mul))
print(a+b)
print(a-b)
print(a*b)'''

#if-condition by using comparision operators
#<,>,<=,>=,!=,==
'''a=10
if a<1:
    print("true")'''

'''a=10
if a>1:
    print("true")'''

'''a=10
b=30
if a<=b:
    print("true")'''

'''a=15
b=7
if a>=b:
    print("true")'''

'''a=3
b=6
if a!=b:
    print("true")'''

'''a=5
b=5
if a==b:
    print("true")'''

'''a=int(input("a value"))
b=int(input("b value"))
if a>b:
    print("true")'''

'''a=int(input("a value"))
if a!=20:
    print("true")'''

'''a="python"
if a=="python":
    print("true")'''

'''a=input("data")
if a=="python":
    print("true")'''

#if-condition by using logical operators
#and,or,not
'''a=2
b=4
if a<b and b>a:
    print("true")'''

'''a=2
b=4
if a<b and b<a:
    print("true")'''

'''a=5
b=7
if a<=b and b>=a:
    print("true")'''

'''a=9
b=11
if a!=b and b==a:
    print("true")'''

'''a=1
b=3
if a<b or b>a:
    print("true")'''

'''a=8
b=12
if a!=b or b==a:
    print("true")'''

'''a=2
b=4
if a!=b or b==a:
    print("true")'''

'''a=5
b=10
if  not a<b and b>a:
    print("true")'''

'''a=5
b=10
if  not a<b :
    print("true")'''

'''a=int(input("a value"))
b=int(input("b value"))
if a<b and b>a:
    print("true")'''

'''a=4
b=9
if not a<b or a!=b:
    print("true")'''

#if condition by using identify operators
#is,is not
'''a=2
if type(a) is int:
    print("it is int")'''

'''a=2
if type(a) is not int:
    print("it is int")'''

'''a=int(input("enter the value"))
if type(a) is int:
    print("true")'''

'''a="pyhton"
if type(a) is str:
    print("it is str")'''

'''a="pyhton"
if type(a) is not str:
    print("it is str")'''

'''a=str(input("data"))
if type(a) is str:
    print("it is str")'''


'''a=9.9
if type(a) is float:
    print("it is float")'''


'''a=9.9
if type(a) is not float:
    print("it is float")'''

'''a=float(input("enter the value"))
if type(a) is float:
    print("it is float")'''

#if condition by using membership operators
#in, not in

'''a=[10,20,30,40,50]
if 40 in a:
    print("true")'''

'''a=[10,20,30,40,50]
if 40 not in a:
    print("true")'''

'''a=[10,20,30,40,50]
if 60 not in a:
    print("true")'''

'''a=int(input("a value'))
if 40 in a:
    print("true")''' #error

'''a=[4,5,6,7,8,9]
b=int(input("value"))
if b in a:
    print("true")'''

#if-else conditions by using comparision
'''a=2
b=4
if a<b:
    print("true")
else:
    print("false")'''

'''a=2
b=4
if a>b:
    print("true")
else:
    print("false")'''

'''a=7
b=11
if a!=b:
    print("true")
else:
    print("false")'''

'''a=int(input("a value"))
b=int(input("b value"))
if a<b:
    print("less")
else:
    print("true")'''

#if-else condition by using logical operators
#and,or,not

'''a=2
b=3
if a<b and b>a:
    print("true")
else:
    print("false")'''

'''a=5
b=2
if a<=b and b>=a:
    print("true")
else:
    print("false")'''

'''a=2
b=3
if a!=b and b==a:
    print("true")
else:
    print("false")'''

'''a=8
b=5
if a<b or b>a:
    print("true")
else:
    print("false")'''

'''a=8
b=7
if a!=b or b==a:
    print("true")
else:
    print("false")'''

'''a=2
b=3
if a<=b or b>=a:
    print("true")
else:
    print("false")'''

'''a=2
b=3
if  not a<b and b>a:
    print("true")
else:
    print("false")'''

'''a=5
b=8
if not a<b or b>a:
    print("true")
else:
    print("false")'''

'''a=int(input("a value"))
b=int(input("b value"))
if a<b and b>a:
    print("true")
else:
    print("false")'''

#if-else condition by using identity operators
#is,is not
'''a=5
if type(a) is int:
    print("true")
else:
    print("true")'''

'''a=5
if type(a) is not int:
    print("true")
else:
    print("false")'''

'''a=9.9
if type(a) is float:
    print("true")
else:
    print("false")'''

'''a=9.9
if type(a) is not float:
    print("true")
else:
    print("true")'''

'''a="madhu"
if type(a) is str:
    print("true")
else:
    print("name")'''

'''a="madhu"
if type(a) is not str:
    print("false")
else:
    print("name")'''

'''a=int(input("enter a value"))
if type(a) is int:
    print("true")
else:
    print("true")'''

'''a=float(input("enter a value"))
if type(a) is float:
    print("true")
else:
    print("true")'''

'''a=str(input("madhu"))
if type(a) is str:
    print("true")
else:
    print("false")'''
#if-else by using membership operators
#in,not in
'''a=[5,6,7,8,9]
if 8 in a:
    print("true")
else:
    print("true")'''

'''a=[5,6,7,8,9]
if 10 not in a:
    print("true")
else:
    print("true")'''

a=[4,5,6,7,8,9]
b=int(input("value"))
if 9 in a:
    print("true")
else:
    print("true")

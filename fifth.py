#day 5
print("tuple is ordered ,immutable,support shetorgenous data ,allows duplicates ")
a=(10,20,30,40)
print(type(a))
b=tuple((10,20,30,40,False,99.89))
print(b)
print(a[0:2])
print("-----")
print("unpacking concept")
m,n,o,p=a#unpacking elemnts of tuple
print(m,n,o,p)
print(type(m))    # it wil print int  beacuse m has integaer value
print("----")
print("set is unordered,doesnt allow duplicate")
f1={"apple","mango"}
f2={"rasberry","banana"}
f1.update(f2)
print(f1)
f1.discard("apple")
print(f1)
print("----")
A = {10, 20, 30, 40}
B = {30, 40, 50, 60}
print("Union:", A | B)    #All elements
print("Intersection:", A & B) #Common elements
print("Difference:", A - B) #Only first set's elements
print("Symmetric Difference:", A ^ B) #Non-common elements
print("using inbuild methods")
print(A.union(B))
print(A.intersection(B))
print(A.difference(B))
print(A.symmetric_difference(B))
print("---")
print("fucntion in python")
def Table(num): # num is parameter 
    for i in range(1,11):
        print(f"{i*num}")
Table(12)    # acutal value we have passed is 12 that is called argument
print("---")
Table(20)
print("----")
no=int(input("enetr number: "))
def table(no):
    for i in range(1,6):
        print(f"{i*no}")
table(no)
print("----")
def greetings():
    return "good night!!"   #it doesnt not print anything on conosle ,so we reuire to call fucntion in print
print(greetings())   
result=greetings()  # as fucntion retunr value to print that store into variable and then print
print(result)
print("-----")
def Addition (a,b,c,d):  #a,b,c,d are paramters
    return a+b+c+d
print(Addition(1,2,3,4))   #1,2,3,4 are arguments  
print("----")
def greet(name):
    return f"hello,{name}!"
msg=greet("sakshiii")   #calling fucntion 
print(msg)    
print("----")
output=lambda a,b: a-b    # one line fucntion 
print(output(4,3))
print("----")
def login(name="guest"):
    print(f"hello {name}!!")
login()  #takes default paramter
login("sakshihii")
print("-----")
def add_numbers(*args):
    print(type(args))
    return sum(args)
print(add_numbers(10,20))
print(add_numbers(20,30,40,50))
print("----")
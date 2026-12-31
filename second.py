#day2
print(8>0)
print(7<1)
print(3<=8)
print(5>=9)
print(3!=0)
print(7!=7)
a=True
b=False
print(a and b)
print(a or b)
print(not a)
print(3==6 and 8>=9)
print(7>8 or 0<1)
print(not(8>0))
print("--")
x=369
print(x)
x+=3
print(x)
x-=2
print(x)
x*=9
print(x)
x%=3
print(x)
x/=3
print(x)
x**=2
print(x)
x//=3
print(x)
p=9
q=p
print(p is q)
print(p is not q)
print("---")
k="mera tuzse hai pehle ka nata koi uhi nahi dil rubhata koi"
print( "tuzse" in k)
print("saksh" in k)
print("mera" not in k)
print("paise" not in k)
print(type(k))
age=21
print("---")
if age>=18:
    print("eligible for voting")
else:
    print("not eligible for voting")    
print("---")
score=int(input("enter your marks :")   ) 
if score>65:
    print("you got grade B")
elif 40 < score <50:
    print("you got grade C")
else:
    print("you got grade below than B")    
print("---")
AGE=int(input("enter age:"))
Country=input("enter Country:").lower()
if AGE>=18:
    if(Country=="india"):   # Country.lower()
        print("you can start a business in INDIA")
    else:
        print("you are not INDIAN citizen")    
else: 
    print("you can not start business in INDIA")       
print("-----")
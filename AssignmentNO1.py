
#QUE1-Check if a number is positive, negative, or zero.
num1=int(input("enter 1st number: "))
num2=int(input("enter 2nd number: "))
num3=int(input("enter 3rd number: "))
num4=int(input("enter 4th number: "))
if(num1>0):
     print(f"{num1} is positive")
elif(num1<0):
     print(f"{num1} is negative")  
elif(num1==0):
     print(f"{num1} is zero")
else:
     print("invalid number has been entered")          

#QUE2-Check whether a number is even or odd.
if(num1%2==0):
     print(f"{num1} is even number")
else:
     print(f"{num1} is odd number")    

#QUE3-Find the greater of two numbers.
if(num1>num2):
     print(f"{num1} isgreater than {num2}")
elif(num2>num1):
     print(f"{num2} is greater than {num1}")       
elif(num1==num2):
     print(f"{num1} is equal to {num2}")   
else:
     print("invalid number")

#QUE4-Find the greatest of three numbers.
if(num1>num2 and num1>num3):
     print(f"{num1} is greter than {num2} and {num3}")
elif(num2>num3 and num2>num1):
     print(f"{num2 } is greter than {num3} and {num1}") 
elif(num3>num1 and num3>num2):
     print(f"{num3 } is greter than {num1} and {num2}") 
elif(num1==num2==num3):
     print(f"all numbers ar equal")    
else:
     print("invalid number")         

#QUE5-Check if a person is eligible to vote (age ≥ 18).
age=int(input("enter age of person: "))
if(age>=18):
     print("person is eligible for voting")
else:
     print("person is not eligible of votingb")

#QUE6-Check whether a year is a leap year
year=int(input("enter year: "))
if(year%4==0):
     print(f"{year} is a leap year")
else:
     print(f"{year} is a non leap year")    

#QUE7-Check if a character is a vowel or consonant.
char=input("enter a character: ")
if(char== "a|e|i|o|u"):
     print(f"{char} is vowel")
else:
     print(f"{char} is consonant")

#QUE8-Check whether a number is divisible by 5 and 11.
if(num1%5==0 and num1 % 11 ==0):
    print(f"{num1} is divisible by both 5 and 11")
else:
     print(f"{num1} is not divisible by both 5 and 11")    

#QUE9-Check if a number is a multiple of both 3 and 7
if(num2 %21 ==0):
     print(f"{num2} is a multiple of both3 and 7")    
else:
     print(f"{num2} is not a multiple of both3 and 7")

#QUE10-Assign grades based on marks:90–100: A 80–89: B 70–79: C 60–69: D Below 60: F
grade=int(input("enter a grade: "))
if(90<=grade>=100):
     print("you got garde A")
elif(80<=grade>=89):
     print("you got grade B") 
elif(70<=grade>=79):
     print("you got grade C")
elif(60<=grade>=69):
     print("you got grade D")
elif(grade<=60):
    print("you got grade F")      
else:
    print("invalid grade ")            

# #QUE11- Check if a character is uppercase or lowercase.
if('Z'<=char>='A'):
    print(f"{char} is in uppercase")
elif('z'<= char >='a'):
    print(f"{char} is in lowecase")
else:
    print("invalide character")        

# #QUE12-Find whether the entered alphabet is a vowel using if-elif.
if(char=='a'):
    print(f"{char} is vowel")
elif(char=='e'):
    print(f"{char} is vowel")
elif(char=='i'):
    print(f"{char} is vowel")
elif(char=='o'):
    print(f"{char} is vowel")        
elif (char=='u'):
    print(f"{char} is vowel")
else:
    print(f"{char} is not a  vowel")    

#QUE13-Check if three sides can form a triangle.
side1=int(input("enter side1: "))
side2=int(input("enter side2: "))
side3=int(input("enter side3: "))
if(side1+side2>side3):
    print(f"traingle can be formed using sides: {side1},{side2},{side3}")
elif(side2+side3>side1):
    print(f"traingle can be formed using sides: {side1},{side2},{side3}")
elif(side3+side1>side2):
    print(f"traingle can be formed using sides: {side1},{side2},{side3}")

#QUE14- Determine the type of triangle (Equilateral, Isosceles, Scalene).
if(side1==side2==side3):
    print("given trangle is equilateral triangle")
elif(side1==side2 | side2==side3 | side3==side1):
    print("given triangle is isoscles triangle")
else:
    print("given triangle is scalene triangle")      

#QUE15-Find the largest among four numbers.
if(num1>num2 and num1>num3 and num1>num4):
    print(f"{num4}  is greter than {num1},{num2},{num3}")
elif(num2>num3 and num2>num4 and num2>num1):
    print(f"{num2} is greater than {num1},{num3},{num4}")
elif(num3>num4 and num4>num1 and num4>num2):
    print(f"{num3} is greater than {num1},{num2},{num3}")
elif(num4>num1 and num4>num3 and num4>num2):
    print(f"{num4} is greater than {num1},{num2},{num3}")
else:
    print("invalide state ")   

#QUE16-Check whether a number is a three-digit number.-- 1st approch
a=input("enter a digit: ")
if(len(a)==3):
    print(f"{a} is three digit number ")
else:
    print(f"{a} is not a three digit number ")    

#QUE16-Check whether a number is a three-digit number.-- 2nd approch
if(999<=num1>=100 | -999 <=num1>= -100 ):
    print(f"{num1} is three digit number")
else:
    print(f"{num1} is not a three digit number ") 

#QUE16-Check whether a number is a three-digit number.-- 3rd approch
if(num1 in range(100,1000)):
     print(f"{num1} is three digit number")
else:
     print(f"{num1} is not a three digit number ") 

#QUE17-Calculate electricity bill using slab rates.
units=int(input("enter electricity unit is used: "))    
if units<=100:
    bills=units*2
elif units <=200:
    bills=units*3
else:
    bills=(100*2)+(200*3)+(units-200)*5
print("total electricity bill is: ",bills)           

#QUE18-Calculate income tax based on income slabs.
income = int(input("Enter your annual taxable income: "))
if income <= 400000:
    tax = 0
elif income <= 800000:
    tax = (income - 400000) * 0.05
elif income <= 1200000:
    tax = (400000 * 0.05) + (income - 800000) * 0.10
elif income <= 1600000:
    tax = (400000 * 0.05) + (400000 * 0.10) + (income - 1200000) * 0.15
elif income <= 2000000:
    tax = (400000 * 0.05) + (400000 * 0.10) + (400000 * 0.15) + (income - 1600000) * 0.20
elif income <= 2400000:
    tax = (400000 * 0.05) + (400000 * 0.10) + (400000 * 0.15) + (400000 * 0.20) + (income - 2000000) * 0.25
else:
    tax = (400000 * 0.05) + (400000 * 0.10) + (400000 * 0.15) + (400000 * 0.20) + (400000 * 0.25) + (income - 2400000) * 0.30
print("Income Tax: ", tax)

#QUE19-Check if a student passes (minimum 35 marks in each subject).

sub1 = int(input("Enter marks Subj 1: "))
sub2 = int(input("Enter marks Sub 2: "))
sub3 = int(input("Enter marks Sub: "))
if sub1 >= 35 and sub2 >= 35 and sub3 >= 35:
    print("Student is PASS")
else:
    print("Student is FAIL")

#QUE20-Find whether a number is within a given range.
b=int(input("enter a number: "))
if(b in range(10,999)):
    print(f"{b} is in given range")

#Que21-Build a simple calculator using if-elif-else (+, -, *, /).
operator=input("enter opeator +,-,*,/ : ")
if(operator == "+"):
    print(f" {num1} + {num2} --> ",num1+num2)
elif(operator == "-"):
     print(f" {num1} - {num2} --> ",num1-num2) 
elif(operator == "*"):
     print(f" {num1} * {num2} --> ",num1*num2)      
elif(operator == "/"):
     print(f" {num1} / {num2} --> ",num1/num2)
else:
    print("imnvalide operator")     

#QUE22-Check if a year is a century leap year.

Year = int(input("Enter a year: "))
result = "Century Leap Year" if Year % 400 == 0  else "Not a Century Leap Year"
print(result)

#QUE23-Determine the season based on the month number.
number=int(input("enter month number: "))
if(number in range(2,6)):
    print("month is in summer season")
elif(number in range(6,10)):
    print("month is in rainy season")
else:
    print("month is in winter season")    

#QUE24-Find the number of days in a month
month = int(input("Enter month number (1-12): "))
year = int(input("Enter year: "))
if month == 2:
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        print("Number of days: 29")
    else:
        print("Number of days: 28")
elif month in (1, 3, 5, 7, 8, 10, 12):
    print("Number of days: 31")
elif month in (4, 6, 9, 11):
    print("Number of days: 30")
else:
    print("Invalid month number")
   

#QUE25-Check whether a password meets minimum conditions (length, digits, etc.)
password = input("Enter a password: ")
if (len(password) == 8 and
    (any(char in "!@#$" for char in password) or
     any(char.isdigit() for char in password))):
    print(f"{password} is valid")
else:
    print(f"{password} is not valid")
   
#QUE26-Determine ticket price based on age category.
if(age<=18):
    print("ticket is Rs.20")
elif(19 <= age <= 45):
    print("ticket is Rs.50")
else:
    print("ticket is free for senior citizen")

#QUE27-Calculate discount based on purchase amount.
amount=int(input("enter purchase amount: "))
if(1000<=amount>=5000):
    print("you got 5% of discount")
elif(5000<=amount>=10000):
    print("you got 8% of discount")
elif(amount>10000):
    print("you got 9% of discount")
else:
    print("you got no discount ")          

#QUE28-Check if a person is eligible for a driving license (age and eyesight condition).
eyesight = input("Is your eyesight good? (yes/no): ")
if age >= 18 and eyesight == "yes":
    print("You are eligible for a driving licence")
else:
    print("You are not eligible for a driving licence")

#QUE29-Create a login system with username and password validation.

username = input("Enter username: ")
password = input("Enter password: ")

if username == "sakshi" and password == "sakshi@20":
    print("Login successful!")
else:
    print("Invalid username or password")

#QUE30-Create a menu-driven program using if-elif-else with options like:Addition,Subtraction,Multiplication,Division,Exit
print("----- CALCULATOR MENU -----")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Exit")
choice = int(input("Enter your choice: "))
match choice:
    case 1:
        print("Addition =", num1 + num2)
    case 2:
        print("Subtraction =", num1 - num2)
    case 3:
        print("Multiplication =", num1 * num2)
    case 4:
        if num2 != 0:
            print("Division =", num1 / num2)
        else:
            print("Cannot divide by zero")
    case 5:
        print("Thank you! Exiting calculator.")
    case _:
        print("Invalid choice")





      
#day 3
day = int(input("enter value: "))
match day:
    case 1:
        print("Monday")
    case 2 :
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("friday")
    case 6:
        print("saturday")
    case 7:
        print("sunday")            
    case _:
        print("Invalid day")

print("-----")
print("implicit type conversion")
a=9
b=9.89
print("addition after type conversion:",a+b)
print("----")
print("explicite type conersion")
c=int(b)
print("explicte type conversion of value b :",c)
print("----")
for i in range(2,21,2):
    print(i)
print("----")    
name="sakshi"
age=21
print(f"my name is {name} and age is {age}") # formatted string
print("----")
num=int(input("enter number: "))
for i in range(1,11):
    print(f"{num} * {i} ={num*i}")
print("----")
print("continue statement")
for i in range(1,11):
    if i==4:
        continue  # skips value and rest is printed
    print(i)
print("break statemnt")
for i in range(1,11):
    if i==4:
        break # it stops iteration when condiiton is satisfied
    print(i)  
print("---") 
word="sak shi kum bhar"
for i in range(len(word)):
    print(word[i])     
print("---")
Word="paisa paisa kyun karti hai paise pai kyu marti hai"
for i in range(len(Word)):
    if(Word[i]==" "):
        continue# it skips space and rest is printed 
    print(Word[i])    
print("----")
result=word.replace(" ","9")     #replaces space with number 9
print(result)   
print("---")
print("another logic to replace character without using inbuild python function--")
output=""
for i in range(len(word)):
    if word[i]==" ":
        output+="9"
        continue
    output+=word[i] 
print(output)    

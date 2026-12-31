#day4
l="sakshi"
for i in range(len(l)):
    print(i,l[i])
print("-----")    
list1=["name","age","year","department"] 
for ch in list1:
    result=ch.upper()
    print(result)   
print("-----")
i=0
while(i<=5):
    print(i)
    i+=1
print("---")
Word = "paisa paisa"
j = 0
while j < len(Word):
    if Word[i] == " ":
        j += 1
        continue
    print(Word[j])
    j += 1
print("----")
word = "paisa paisa"
output = ""
for i in range(len(word)):
    if word[i] == " ":
        output += "9"
        continue
    output += word[i]
print(output)
print("----")
print("list== supports hetrogenous data type,immutable,maintain order of insertion,allows duplicate")
student_details=["name","age","department","sem","projects"]
print(student_details[::-1]) # reverses the list
print(student_details[::2])
print(student_details[2:])
student_details.append("course") # add element at last
student_details.insert(3,"email") # insert element at specified postion
student_details2=["address","city","guardian name"]
student_details.extend(student_details2) # extends one list to end of other list
print(student_details)
student_details2.remove("address") # remove address elemnt
student_details2.pop(1) # removes index speficed elemnt
print(student_details2)
student_details2.clear() # clears whole list
print(student_details2) # print empty list
student_details.sort()
print(student_details) #sorts list
student_details.reverse() # reverses lsit
print(student_details)
b=student_details.count("name")
print(b)
c=list((1,2,3,4)) # creating a list using list function
print(c)
print("----")
print("dictonry is mutable,ordered,allows unique key,allows hetrogenous data")
person={"name":"sakshi","age":21,"designation":"intern","city":"solapur"}
person['hobbies']=["dancing","sleeping"] # added hibbies to dict
person["city"]="pune"
print(person)
print(person["hobbies"][1])  #retunr 1st index value of hobbies key
person.pop("hobbies") # removes hibbies key
print(person)
college=dict({"name":"NKCOET","city":"solapur"})   # creating a list using dict fucntion
print(college)
print(college.get("name"))  #suing get fucntion we can acces value of key
print(college.get("age"))     #retunr none or if key not found
print(college.keys())   #retunrs all keys
print(college.values())  #retunrs all values 
print(college.items())    # retunr key value ppair
college.clear()     #clears dictonry
print(college) #retunr empty dict after clearning dict
print("-----")



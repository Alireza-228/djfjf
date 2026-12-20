# -*- coding: utf-8 -*-
"""
Created on Tue Nov 17 19:22:20 2026

@author: PC123
"""
"""
file = open("test83.text","w")

file.write("hello alireza")
file.write("/n hi alireza")

file.close()

print("------------------------------------")

file = open("test83.text" , "r")

file82 = file .read()

print(file82)

file.close()

print("--------------------------------------")

file = open("test83.text", "a")

file.write("/n age = 22 , city = shahrebabak")

file.close()

print("----------------------------------------")

with open("test81.text","w") as file80 :
    file80.write("hello alireza akbari")
    
    
name = input(" enter your name: ")
famili = input("enter your famili : ")
age = input("enter your age : ")



with open("test28.text" , "w") as file28:
    file28.write(name)
    file28.write(famili)
    file28.write(age)


a = True

print(type(a))


print(2>1)
print(2>=1)

name = "ali"

print(name== "ALI")


age = 30

print(age >20)

my_list = ["ali" , "hosin" , "ali" ] 

print("ahmad" in my_list)

print("----------------------------")



city = input("enter your city :")

age = int(input("inter your age : "))


print(age > 18 and city == "ker")


print(age >18 or city == "ker")


print(not True)

print(not False)





age = int(input("evter your name :"))


if age < 18:
    print("sallam bache")
if age >= 30:
    print("salam mosen")

print("------------------------------")


sen = int(input("enter your name: "))

if sen < 18 :
    print("salam bache")
elif sen < 40 :
    print("salam miyansal")
elif sen < 90 :
    print("salam mosen")
elif sen < 150 :
    print("wow")
else :
    print("bikhiyal")
    
print("----------------------------------------")



action = "soot"

scors = 0

if action == "shoot" :
    print("oh shoot kard")
elif action == "pass" :
    print("pass dad be dostesh")
elif action == "gool" :
    print("gooooool")
    scors += 1
else :
    print("che kardi")

if scors > 0 :
    print(f"win {scors}")
    
else:
     print("bazi badi bood")
     
print("------------------------------")

number = int(input("enter your number :"))

if number %2 == 0 :
    print("even")
else:
    print("odd")

print("----------------------")

x = 5
y = 2
print(x ** y)


name = "Python"
print(name[0])


name = "Python"
print(name[-1])


text = "hello world"
print(text.split())

name = "Ali"
print(len(name))

a = [10, 20, 30]
print(a[1])


a = [1, 2, 3]
a.append(4)
print(a)


a = (10, 20, 30)
print(a[0])


a = {"a" , "b"}

b = {"c"}



age = int(input("enter your age : "))

if age >= 18 :
    print("you can enter ")
else :
    print("you can not enter ")

    
score = 19 

if score >= 10:
    print("passed")    
    
elif score >= 18:
    print("excellent")
    
    
print("-------------------------------")


for i in range(6):
    print("hello Alireza")
    
print("-----------------------")

for i in range(1,11,2):
    print(i)

print("--------------------------")

for i in range(0,11,2):
    print(i)

print("------------------------------")


name = "Alireza"

for i in name :
    print(i)



for i in range(8):
    print("hello work")
    
print("--------------------------")

name = "alireza"
cunt = 0 
for i in name:
    if i == "a" :
        cunt+= 1 
print(cunt)

print("---------------------")


my_list = ["alireza" , "sara" , "saba" , "sara"]

cunt = 0

for i in my_list:
    if i == "sara" :
        cunt+=1
        print(i)
    
print(cunt)

print("-------------------")

my_number = [1 ,2,5 , 7 , 9 ,6 , 4 ,8 , 10 ]

cunt  = 0 

for i in my_number :
    if i %2 ==0 :
        print(i)
        print(f"{i} is even")
        cunt+=1
    else:
        print(f"{i} is odd")
print(f"we had {cunt} even numbers")

print("-----------------------")


people = (("hossin",28) , ("alireza",22) , ("sima",12) ,( "mina",33))

for name,age in people:
    print(f"{name} is {age} old")


print("--------------------------")

peple1 = {"hossin" : (28 , 185) ,
          "alireza" : (30 ,189),
          "sara" : (45 , 198), 
          
          }


for i in peple1:
    print(i , peple1[i][1])


#جلسه آخر از اینجا به بعد 

my_list = ["alireza" , "sara" , "saba" , "sara"]

count = 0
count1 = 0
for i in my_list:
    if i  == "alireza":
        count+=1
    if i =="sara":
        count1+=1
print(count)
print(count1)

print("------------------------------")


perso2 = { "name" : "alireza",
          "age":20,
          "city" : "sahrebabak"
          
          }
for i , j in perso2.items():
    print(i,j)
    
    
print("-----------------------------")

i = 0 
while i <=20 :
    if i %2 == 0 :
        print(i)
    i +=1

print("---------------------------")

students = []

name = input("Enter student name (exit to stop:) ")

while name != "exit":
    
    students.append(name)
    
    name = input("Enter student name (exit to stop:) ")
    
print("student list :")

for student in students:
    print(student)

print("-----------------------------------")

num = [1,2,21,3,7,8,6,3,2]
for a in num :
    if a == 3 :
        break
    print(a)
print("-------------------------------")
for a in num :
    if a == 3 :
        continue
    print(a)

print("-------------------------")


num  = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10 ]

even_num = []

for num1 in num :
    if num1 %2 ==0 :
        even_num.append(num1)
        
print(even_num)


"""
"""
# جلسه  اخر اخر 23 اذر

n= []

for i in range(1,50):
    if i %2 == 0:
        n.append(i)
        
print(n)

print("------------------------")


l = [2,4,6,8]

nl=[]

for i in l:
    
    nl.append(i**2)
    
print(nl)

print("-----------------------------")

my_list = [ 3 ,4 ,6 ,7 ,25 ,23 ,76 ,45 ]

new_list = [ a ** 3 for a in my_list]

print(new_list)


print("-----------------------------")

ml = [2 ,3 ,4 ,8 ,34 ,76 ,98 ,67 ,23]

new_num = [a for a in ml if a%2 == 0 ]

print(new_list)

new_num = [a for a in ml if a%2 != 0 ]

print(new_list)
print("---------------------------")


mls = [2 ,3 ,4 ,8 ,34 ,76 ,98 ,67 ,23 , 3.14 , 32.2 , 1.2 , 112.1]

ne_list = [s for s in mls if type(s) == float]

print(ne_list)

print("---------------------------------")


for a in range(10):
    for b in range(10):
        print(a*b , end="\t")
    print()
        
print("-------------------------------")

nam = [ "alireza" , "kosar" , "mohsen"]

for i,j in enumerate(nam):
    print(i,j)
    
    
print("---------------------------------")

name = [ "alireza" , "kave" , "hossin"]

famili =["akbari" , "askari" , "samani"]

age = [ 22 , 28 , 33]


for d in zip(name , famili , age):
    print(d)

my_dict = dict(zip(name, age))
print(my_dict)
print("--------------------------")

"""
"""
# جلسه 29 آذر


from random import randint


print(randint(1, 150))

print("------------------------------------")

from random import randint

for i in range(8):
    number = randint(1, 120)
    print(number)


print("---------------------------")



from random import choice


names = [ "alireza" , "kave" , "hossin"]

name = choice(names)

print(name)

print("==================")

# این همون پلن قبلیه همون کارو انجام میده 



import random

names = [ "alireza" , "kave" , "hossin"]

name = random.choice(names)

print(name)

print("------------------------------")


from random import randint

ans = randint(1, 100)

while True:
    
    gusse = int(input("adad ro hads bezan ? "))
    
    if gusse == ans:
        print("wooooooow")
        break
    elif gusse < ans :
        print("balatar")
        
    else:
        print("paeintar")
        
        
print("---------------------------")

"""

def hello():
    print("hello word")
    
    
hello()
hello()


print("----------------------")



































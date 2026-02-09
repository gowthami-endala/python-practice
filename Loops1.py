

#Entering Input and basic printing it
age = input("What is your Age:"  )
print("Your age is " + age)

#Conditional Loops
condition = False
name = "Gowthami"
if condition == True:
    print ("Condition was 1True")
elif name == "John":
    print ("Hello John")
elif name == "Osaka":
    print ("Hello Osaka")

else:
    print ("Condition is False")

#Checking items in the list

dogs = ["Teddy", 3, "Whisky",4 ]
print ("Teddy" in dogs)
print ("Rasky" in dogs)
# Updating the list 
dogs[2]= "Cuty"
print(dogs)
print(dogs[-2])
print(dogs[1:3]) #Output is 3,Cuty
print(dogs[:3])
print(dogs[1:])
print(len(dogs))
dogs.append("Sweetu")
print(dogs)

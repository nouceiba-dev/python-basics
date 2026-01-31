#This file is for easy exersices about "random"
# we must write the (,) between numbers not (.)
#Exerxise 1:
import random
my_number = random.randint(0,10)
print(my_number)

#Exerxise 2:
import random
my_random = random.randint(10,48)
print(my_random)

#Exerxise 3:
import random
my_rand = random.randint(-5,+5)
print(my_rand)


import Siba
print(Siba.course)
print(Siba.level)


#Exerxise 4: guess a number
import random
pin_code = random.randint(1000,9999)
user_guess = int(input("guess a 4-digits PIN code:\n"))

if len(str(user_guess)) != 4 :
    print("Please enter 4 digits")
elif user_guess == pin_code :
    print("Success! PIN code matched")
else : 
    print("Failure! PIN code not matched")
    print(f"The computer generate this PIN : {pin_code}")
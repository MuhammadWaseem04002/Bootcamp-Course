# Loops
import random
secret=random.randint(1,50)
get_number=int(input("Guess: "))
attempt=0
while(get_number!= secret):
    attempt=attempt+1
    if get_number>secret:
        print("Too high")
    else:
        print("Too low")
    get_number=int(input("Guess: "))
print("Correct! ",attempt," attempts")
#Program No 01
get_number=int(input("Enter a number: "))
if get_number%2==0:
    print("The number is even")
else:
    print("The number is odd")
    
    
    
    
    
# #Program No 02
get_unit=int(input("Enter the unit consumed:"))
if get_unit<=100:
    print("your electricity bill is: ",get_unit*10)
elif get_unit>100 and get_unit<=200:
    calculated_bill=(100*10)+(get_unit-100)*20
    print("Your calculated bill is: ",calculated_bill)
elif get_unit>200 and get_unit<=300:
    calculated_bill=(100*10)+(100*20)+(get_unit-200)*30
    print("You calculated bill is: ",calculated_bill)
else:
    calculated_bill=get_unit*40
    print("Your calculated bill is: ",calculated_bill)
    
    
    
#Username maker
name=input("Enter your name: ")
dob=int(input("Enter your birth year: "))
dob=str(dob)
lowercase_name=name.lower().strip()
no_space_in_name=lowercase_name.replace(" ","")
username=no_space_in_name+dob
print("Your username is: ",username)

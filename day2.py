'''
sub1_marks=float(input("Enter first subject marks: "))
sub2_marks=float(input("Enter second subject marks: "))
sub3_marks=float(input("Enter third subject marks: "))
if sub1_marks and sub2_marks and sub3_marks>100 or sub1_marks and sub2_marks and sub3_marks<0:
    total_marks=sub1_marks+sub2_marks+sub3_marks
    percentage=(total_marks/300)*100
    print("Total: ",total_marks,"/300")
    print("Percentage: ",percentage)
    if percentage>=80:
        print("Grade: A")
        if percentage>=90:
            print("Excellent")
    elif percentage>=60:
        print("Grade: B")
    elif percentage>=40:
        print("Grade: C")
    else:
        print("Fail")
else:
    print("Enter the marks between 0 and 100")
    
    
 '''   
    
    
    
    
    
    
    
    

'''
sub1_marks=float(input("Enter first subject marks: "))
if sub1_marks<0 and sub1_marks>100:
    sub2_marks=float(input("Enter second subject marks: "))
    if sub2_marks<0 and sub2_marks>100:
        sub3_marks=float(input("Enter third subject marks: "))
        if sub3_marks<0 and sub3_marks>100:
            total_marks=sub1_marks+sub2_marks+sub3_marks
            percentage=(total_marks/300)*100
            print("Total: ",total_marks,"/300")
            print("Percentage: ",percentage)
            if percentage>=80:
                print("Grade: A")
                if percentage>=90:
                    print("Excellent")
            elif percentage>=60:
                print("Grade: B")
            elif percentage>=40:
                print("Grade: C")
            else:
                print("Fail")
        else:
            print("Enter the marks between 0 and 100")    
    else:
        print("Enter the marks between 0 and 100")
else:
    print("Enter the marks between 0 and 100")    
    
'''

    
'''
sub1_marks=float(input("Enter first subject marks: "))
sub2_marks=float(input("Enter second subject marks: "))
sub3_marks=float(input("Enter third subject marks: "))
while sub1_marks<0 or sub1_marks>100 or sub2_marks<0 or sub2_marks>100 or sub3_marks<0 or sub3_marks>100:
    print("Please enter marks between 0 and 100")
    sub1_marks=float(input("Enter first subject marks: "))
    sub2_marks=float(input("Enter second subject marks: "))
    sub3_marks=float(input("Enter third subject marks: "))


total_marks=sub1_marks+sub2_marks+sub3_marks
percentage=(total_marks/300)*100
print("Total: ",total_marks,"/300")
print("Percentage: ",percentage)
if percentage>=80:
    print("Grade: A")
    if percentage>=90:
        print("Excellent")
elif percentage>=60:
    print("Grade: B")
elif percentage>=40:
    print("Grade: C")
else:
    print("Fail")
    
'''
''''''
# Subject 1 marks
sub1_marks=float(input("Enter first subject marks: "))
while sub1_marks<0 or sub1_marks>100:
    print("Please enter the makrs between 0 and 100")
    sub1_marks=float(input("Enter first subject marks: "))

# Subject 2 marks
sub2_marks=float(input("Enter second subject marks: "))
while sub2_marks<0 or sub2_marks>100:
    print("Please enter the makrs between 0 and 100")
    sub2_marks=float(input("Enter second subject marks: "))

# Subject 3 marks
sub3_marks=float(input("Enter third subject marks: "))
while sub3_marks<0 or sub3_marks>100:
    print("Please enter the makrs between 0 and 100")
    sub3_marks=float(input("Enter third subject marks: "))


total_marks=sub1_marks+sub2_marks+sub3_marks
percentage=(total_marks/300)*100
print("Total: ",total_marks,"/300")
print("Percentage: ",percentage)
if percentage>=80:
    print("Grade: A")
    if percentage>=90:
        print("Excellent")
elif percentage>=60:
    print("Grade: B")
elif percentage>=40:
    print("Grade: C")
else:
    print("Fail")
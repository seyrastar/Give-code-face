#CS111 Assignment_Seyram Nyakpo

#this section is going to ask for the student ID, and the raw percentage score for three courses
student_id=int(input("Student ID: ")) #this is for realism purposes and dummy IDs would be used as per the task reqs
cs111= float(input("Enter your percentage score for Introduction to Computing Information Systems: "))
#float is used here so that python can do the math with the inputs later on
engl112=float(input("Enter your percentage score for Written and Oral Communication: "))
busa161=float(input("Enter your percentage score for Foundations of Design Entrepreneurship I: "))

#this section is for aesthetic purposes so the text isnt so densely packed

print("---")
print("Semester 1 scores for", student_id)


#Im specifying this so that the Academic standing is automatically a CLEAR and is only changed if the student gets an E in any course without having to chain it to a conditional statement
standing = "CLEAR"

#this section is just outlining the conditions for the respective letter grades and what to print for each course, Im using <= and < so that it captures numbers that are also in decimals
if 85 <= cs111 <= 100:
    print("Introduction to Computing Information Systems: A+ | PASS")
elif 80 <= cs111 < 85:
    print("Introduction to Computing Information Systems: A | PASS")
elif 70 <= cs111 < 80:
    print("Introduction to Computing Information Systems: B | PASS")
elif 60 <= cs111 < 70:
    print("Introduction to Computing Information Systems: C | PASS")
elif 50 <= cs111 < 60:
    print("Introduction to Computing Information Systems: D | PASS")
elif 0 <= cs111 < 50:
    print("Introduction to Computing Information Systems: E | FAIL")
    standing = "CRITICAL" #standing is changed to CRITICAL only under this condition because failing one course means that your academic progression is derailed (even if you pass the others) and in critical condition
else: 
    print("Enter valid Introduction to Computing Information Systems percentage score") #this is so it returns a predetermined output for values that fall outside the regular percentage scale 
    

if 85 <= engl112 <= 100:
    print("Written and Oral Communication: A+ | PASS")
elif 80 <= engl112 < 85:
    print("Written and Oral Communication: A | PASS")
elif 70 <= engl112 < 80:
    print("Written and Oral Communication: B | PASS")
elif 60 <= engl112 < 70:
    print("Written and Oral Communication: C | PASS")
elif 50 <= engl112 < 60:
    print("Written and Oral Communication: D | PASS")
elif 0 <= engl112 < 50:
    standing = "CRITICAL"
    print("Written and Oral Communication: E | FAIL")
else:
    print("Enter valid Written and Oral Communication percentage score")


if 85 <= busa161 <= 100:
    print("Foundations of Design Entrepreneurship I: A+ | PASS")
elif 80 <= busa161 < 85:
    print("Foundations of Design Entrepreneurship I: A | PASS")
elif 70 <= busa161 < 80:
    print("Foundations of Design Entrepreneurship I: B | PASS")
elif 60 <= busa161 < 70:
    print("Foundations of Design Entrepreneurship I: C | PASS")
elif 50 <= busa161 < 60:
    print("Foundations of Design Entrepreneurship I: D | PASS")
elif 0 <= busa161 < 50:
    standing = "CRITICAL"
    print("Foundations of Design Entrepreneurship I: E | FAIL")
else:
    print("Enter valid Foundations of Design Entrepreneurship I percentage score")



#this section is necessary so it does not calculate an average with invalid scores and also does not give an academic standing if the scores entered are not valid
if cs111 < 0 or cs111 > 100 or engl112 < 0 or engl112 > 100 or busa161 < 0 or busa161 > 100:
    print ("Recheck scores entered to see average score and academic standing")
else:
    avg = (cs111 + engl112 + busa161) / 3
    print("Your average score is ",round(avg,2),"%") #Because I made the variables that collect the raw scores float and I made provision for decimals, I used the round function to keep it to two decimal places in case of any recurring decimals. 

    # I nested this if/else statement block within the larger one because without it print an average grade that included invalid scores 
    if 85 <= avg <= 100:
        print("Average Grade: A+")
    elif 80 <= avg < 85:
        print("Average Grade: A")
    elif 70 <= avg < 80:
        print("Average Grade: B")
    elif 60 <= avg < 70:
        print("Average Grade: C")
    elif 50 <= avg < 60:
        print("Average Grade: D")
    else:
        print("Average Grade: E") #i can have the average grade: E exist without defining the parameters because the logical operator above already ensured that before it ran, all inputs were between 0 and 100 so if it did not fall within 50 and 100 it would definitely not fall below 0

    #similarly, this block is nested under the section calculating the total so that an academic standing is only printed if the scores are valid    
    if standing == "CRITICAL":
        print("Academic Standing: CRITICAL")
    else:
        print("Academic Standing: CLEAR") 

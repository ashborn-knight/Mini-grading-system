print("Grading system")

score = float(input("Enter your exams score: "))


if 90 <= score <= 100:
    grade = "A"
elif 80 <= score <= 89:
    grade = "B"
elif 70 <= score <= 79:
    grade = "C"
elif 60 <= score <= 69:
    grade = "D"
elif 0 <= score < 60:
    print("Fail")
    
else:
    print("Score should be between 0 and 100.")
          
print("Your score is: ",score)
print("Grade:",grade)
    
    
    
    
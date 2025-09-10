# Program to find average and grades obotained
maths=int(input("Enter marks in MATHS :"))
science=int(input("Enter marks in SCIENCE :"))
social_science=int(input("Enter marks in SOCIAL SCIENCE :"))
average = (maths+science+social_science)/3
print("\nAverage of marks :",average)
if average>=90 :
    print("\nGrade Obtained : A")
elif  average>=80 and average<89 : 
         print("\nGrade Obtained : B")
elif  average>=70 and average<79 :
         print("\nGrade Obtained : C")
else :
         print("\nGrade Obtained : F")
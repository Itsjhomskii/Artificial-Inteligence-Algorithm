import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# this part is for the data used for ai to be trained to predict the level of the student based on the inputs given by the user

data = {
    "Attendance": [38, 37, 36, 29, 25, 23, 15, 9, 4, 0],
    "Quiz": [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
    "Midterm": [100, 95, 90, 89, 85, 80, 79, 75, 70, 60],
    "Final Project": [100, 95, 90, 89, 85, 80, 79, 75, 70, 60],
    "Performance": [
        "Excellent",
        "Excellent",
        "Average",
        "Good",
        "Poor",
        "Poor",
        "At Risk",
        "At Risk",
        "At Risk",
    ]
}

df = pd.DataFrame(data)

print ("Welcome to the Student Performance Tracker!")
print ("This program will help you track and analyze student performance data.")

# Inputs
name = input("Enter Name: ")
print ("Hello, " + name + "! Let's get started with tracking your performance.")
print ("We have a total of 38 sessions.")
absents = (int(input("How many sessions have you missed? ")))
if absents < 0 or absents > 38:
    print ("Invalid number of absences. Please enter your total number of absences.")
    absents = (int(input("Absents: ")))
attendance = 38 - absents
att_percentage = (attendance / 38) * 100
print ("Your attendance percentage is: " + f"{att_percentage:.2f}" + "%")
print ("Now, let's move on to your grades.")
print ("We had a quiz, a midterm, and a final project. Please enter your scores for each.")
quiz = float(input("Quiz n/10: "))
if quiz < 0 or quiz > 10:
    print ("Invalid Quiz Score. Please enter your correct score.")
    quiz = float(input("Quiz n/10: "))
midterms = float(input("Midterm n/100: "))
if midterms < 0 or midterms > 100:
    print ("Invalid Midterm Score. Please enter your correct score.")
    midterms = float(input("Midterm n/100: ")) 
final_proj = float(input("Final Project n/100: "))
if final_proj < 0 or final_proj > 100:
    print ("Invalid Final Project Score. Please enter your correct score.")
    final_proj = float(input("Final Project n/100: "))


# outputs to show user
print ("Name: " + name)
print ("Attendance: " + str(attendance) + "/38")
print ("Attendance Percentage: " + f"{att_percentage:.2f}" + "%")
print ("Quiz Score: " + str(quiz) + "/10")
print ("Midterm Score: " + str(midterms) + "/100")
print ("Final Project Score: " + str(final_proj) + "/100")
edit = input("Edit inputs? (Y/N): ").lower()

while edit == "y":
    print("\nWhich score do you want to edit?")
    print("1. Attendance")
    print("2. Quiz")
    print("3. Midterm")
    print("4. Final Project")

    choice = input("Enter your choice: ")

    if choice == "1":
        attendance = int(input("Enter new attendance: "))
        att_percentage = (attendance / 38) * 100

    elif choice == "2":
        quiz = float(input("Enter new quiz score: "))

    elif choice == "3":
        midterms = float(input("Enter new midterm score: "))

    elif choice == "4":
        final_proj = float(input("Enter new final project score: "))

    else:
        print("Invalid choice.")

    edit = input("\nEdit inputs? (Y/N): ").lower()
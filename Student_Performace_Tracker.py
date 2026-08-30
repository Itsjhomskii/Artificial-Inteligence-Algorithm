import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import tkinter as tk
import customtkinter as ctk

# Functions
def header(title):
    print("=" * 50)
    print(title.center(50))
    print("=" * 50)
    print()


# TRAINING DATA
# This data will be used to train the AI Decision Tree

data = {

    # 10 Normal Examples
    "Attendance": [38, 37, 36, 29, 25, 23, 15, 9, 4, 0, 34, 32, 30, 35, 28, 20, 36, 27, 31, 24],

    "Quiz": [10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 1, 5, 8, 2, 9, 4, 6, 7, 3, 10],

    "Midterm": [100, 95, 90, 89, 85, 80, 79, 75, 70, 60, 34, 50, 85, 30, 90, 45, 70, 78, 55, 65],

    "Final Project": [100, 95, 90, 89, 85, 80, 79, 75, 70, 60, 100, 70, 60, 95, 50, 90, 80, 65, 85, 40],

    "Performance": [
        "Excellent",
        "Excellent",
        "Excellent",
        "Excellent",
        "Average",
        "Average",
        "Average",
        "At Risk",
        "At Risk",
        "At Risk",
        "At Risk",
        "Average",
        "Good",
        "At Risk",
        "Average",
        "Average",
        "Good",
        "Average",
        "At Risk",
        "Average"
    ]
}


# Turn the data into a Pandas DataFrame
df = pd.DataFrame(data)


# TRAIN THE AI

# Features used by the AI to make its decision
X = df[["Attendance", "Quiz", "Midterm", "Final Project"]]

# The answer the AI is trying to predict
y = df["Performance"]

# Create the Decision Tree
model = DecisionTreeClassifier(random_state=42)

# Train the AI using our data
model.fit(X, y)


# WELCOME MESSAGE

header("STUDENT PERFORMANCE TRACKER")
print("Welcome to the Student Performance Tracker!")
print("This program will help you track and analyze student performance data.\n")


# GET STUDENT NAME

name = input("Enter Name: ")

print()
print("Hello, " + name + "!")
print("Let's get started with tracking your performance. \n")


# GET ATTENDANCE

print("We have a total of 38 sessions.")

absents = int(input("How many sessions have you missed? "))

# Check if the number of absences is valid
while absents < 0 or absents > 38:
    print("Invalid number of absences.")
    absents = int(input("Please enter a number between 0 and 38: "))

attendance = 38 - absents
att_percentage = (attendance / 38) * 100

print(f"Your attendance is {attendance}/38")
print(f"Your attendance percentage is {att_percentage:.2f}%\n")


# GET QUIZ SCORE

print("Now, let's move on to your grades.")
print("We had a quiz, a midterm, and a final project. Please enter your scores for each.")
print("Please enter your scores.")

quiz = float(input("Quiz score (0-10): "))

while quiz < 0 or quiz > 10:
    print("Invalid Quiz Score.")
    quiz = float(input("Please enter a score between 0 and 10: "))


# GET MIDTERM SCORE

midterms = float(input("Midterm score (0-100): "))

while midterms < 0 or midterms > 100:
    print("Invalid Midterm Score.")
    midterms = float(input("Please enter a score between 0 and 100: "))


# GET FINAL PROJECT SCORE

final_proj = float(input("Final Project score (0-100): "))

while final_proj < 0 or final_proj > 100:
    print("Invalid Final Project Score.")
    final_proj = float(input("Please enter a score between 0 and 100: "))


# EDIT INPUTS

edit = input("\nWould you like to edit your inputs? (Y/N): ").lower()

while edit == "y":

    print("\nWhich information would you like to edit?")
    print("1. Attendance")
    print("2. Quiz")
    print("3. Midterm")
    print("4. Final Project")

    choice = input("Enter your choice: ")

    # Edit attendance
    if choice == "1":
        attendance = int(input("Enter sessions attended (0-38): "))

        while attendance < 0 or attendance > 38:
            print("Invalid attendance.")
            attendance = int(input("Enter a number between 0 and 38: "))

        att_percentage = (attendance / 38) * 100

    # Edit quiz
    elif choice == "2":
        quiz = float(input("Enter Quiz score (0-10): "))

        while quiz < 0 or quiz > 10:
            print("Invalid Quiz Score.")
            quiz = float(input("Enter a score between 0 and 10: "))

    # Edit midterm
    elif choice == "3":
        midterms = float(input("Enter Midterm score (0-100): "))

        while midterms < 0 or midterms > 100:
            print("Invalid Midterm Score.")
            midterms = float(input("Enter a score between 0 and 100: "))

    # Edit final project
    elif choice == "4":
        final_proj = float(input("Enter Final Project score (0-100): "))

        while final_proj < 0 or final_proj > 100:
            print("Invalid Final Project Score.")
            final_proj = float(input("Enter a score between 0 and 100: "))

    else:
        print("Invalid choice.")

    edit = input("\nEdit another input? (Y/N): ").lower()


# WEIGHTED PERFORMANCE SCORE

quiz_percentage = (quiz / 10) * 100

weighted_score = (
    (att_percentage * 0.10) +
    (quiz_percentage * 0.20) +
    (midterms * 0.30) +
    (final_proj * 0.40)
)


# DISPLAY STUDENT INFORMATION

header("STUDENT INFORMATION")

print("Name:", name)
print(f"Attendance: {attendance}/38")
print(f"Attendance Percentage: {att_percentage:.2f}%")
print(f"Quiz Score: {quiz}/10")
print(f"Midterm Score: {midterms}/100")
print(f"Final Project Score: {final_proj}/100")
print(f"Weighted Overall Score: {weighted_score:.2f}%")


# AI PREDICTION


# Put the student's information into a DataFrame
student_data = pd.DataFrame({
    "Attendance": [attendance],
    "Quiz": [quiz],
    "Midterm": [midterms],
    "Final Project": [final_proj]
})

# Ask the AI to predict the student's performance
prediction = model.predict(student_data)

# Get the predicted result
performance = prediction[0]


# DISPLAY AI RESULT

header("AI ANALYSIS")

print("Student:", name)
print("Weighted Overall Score:", f"{weighted_score:.2f}%")
print("Predicted Performance:", performance)

if performance == "Excellent":
    print("Great job! Your performance is excellent!")

elif performance == "Average":
    print("Your performance is average. There is room for improvement.")

elif performance == "At Risk":
    print("Your current performance places you at risk.")
    print("Consider improving your attendance and grades.")

print("Disclaimer: AI predictions may be inaccurate.")
print("Results are based on the available training data and may not")
print("always accurately reflect actual student performance.")
print("If the prediction is questionable, please blame the coders.")

print("=" * 50)
from __future__ import annotations
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import customtkinter as ctk

TOTAL_SESSIONS = 38

# ATTENDANCE CALCULATION
def calculate_attendance(absent_sessions: int):
    """Return the total attended sessions and attendance percentage."""

    valid_absent_sessions = max(
        0,
        min(int(absent_sessions), TOTAL_SESSIONS)
    )

    attended_sessions = TOTAL_SESSIONS - valid_absent_sessions

    attendance_percentage = (
        attended_sessions / TOTAL_SESSIONS
    ) * 100

    return attended_sessions, attendance_percentage


# TRAINING DATA
data = {
    "Attendance": [
        38, 37, 36, 29, 25, 23, 15, 9, 4, 0,
        34, 32, 30, 35, 28, 20, 36, 27, 31, 24
    ],

    "Quiz": [
        10, 9, 8, 7, 6, 5, 4, 3, 2, 1,
        1, 5, 8, 2, 9, 4, 6, 7, 3, 10
    ],

    "Midterm": [
        100, 95, 90, 89, 85, 80, 79, 75, 70, 60,
        34, 50, 85, 30, 90, 45, 70, 78, 55, 65
    ],

    "Final Project": [
        100, 95, 90, 89, 85, 80, 79, 75, 70, 60,
        100, 70, 60, 95, 50, 90, 80, 65, 85, 40
    ],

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
        "Average",
        "At Risk",
        "Average",
        "Average",
        "Average",
        "Average",
        "At Risk",
        "Average",
    ],
}

# TRAIN DECISION TREE

df = pd.DataFrame(data)

X = df[
    [
        "Attendance",
        "Quiz",
        "Midterm",
        "Final Project"
    ]
]

y = df["Performance"]

model = DecisionTreeClassifier(
    random_state=42
)

model.fit(X, y)

# MAIN
def main():

    
    # GUI SETTINGS
    ctk.set_appearance_mode("system")
    ctk.set_default_color_theme("blue")

    window = ctk.CTk()

    window.geometry("600x500")

    window.title(
        "Student Performance Tracker"
    )

    # FRAME DEFINITIONS
    welcome_window = ctk.CTkFrame(window)
    welcome_window_2 = ctk.CTkFrame(window)
    attendance_window = ctk.CTkFrame(window)
    grades_window = ctk.CTkFrame(window)
    edit_window = ctk.CTkFrame(window)
    results_window = ctk.CTkFrame(window)

    # VARIABLES
    get_name = ctk.StringVar()
    attendance = 0
    att_percentage = 0.0
    quiz_score = 0.0
    midterm_score = 0.0
    final_project_score = 0.0

    # ENTRY VARIABLES
    absents_entry = ctk.CTkEntry(
        attendance_window,
        placeholder_text="Type here..."
    )
    quiz_entry = ctk.CTkEntry(
        grades_window,
        placeholder_text="0-10"
    )
    midterm_entry = ctk.CTkEntry(
        grades_window,
        placeholder_text="0-100"
    )
    final_project_entry = ctk.CTkEntry(
        grades_window,
        placeholder_text="0-100"
    )

    # FUNCTION: SWITCH WINDOWS
    def switch_window(from_frame, to_frame):
        from_frame.pack_forget()
        to_frame.pack(
            fill="both",
            expand=True
        )

    # FUNCTION: GET GRADE COLOR
    def get_grade_color(grade):
        if grade >= 90:
            return "green"
        elif grade >= 75:
            return "yellow"
        else:
            return "red"

    # FUNCTION: NAME SUBMISSION
    def switch_window_1():
        entered_name = get_name.get().strip()
        name_label.configure(
            text=(
                f"Hello, {entered_name}!"
                if entered_name
                else "Hello, Student!"
            )
        )
        switch_window(
            welcome_window,
            welcome_window_2
        )
        welcome_window_2.after(
            1500,
            lambda: intro_label.configure(
                text="Let's get started with tracking your performance."
            )
        )
        welcome_window_2.after(
            3500,
            lambda: switch_window(
                welcome_window_2,
                attendance_window
            )
        )

    # FUNCTION: SUBMIT ABSENCES
    def submit_absences():
        nonlocal attendance, att_percentage
        try:
            absents = int(
                absents_entry.get()
            )
        except ValueError:
            error_label.configure(
                text="Please enter a valid number."
            )
            return

        if not 0 <= absents <= TOTAL_SESSIONS:
            error_label.configure(
                text=(
                    "Invalid number of absences. "
                    "Please enter a number between 0 and 38."
                )
            )
            return
        attendance, att_percentage = (
            calculate_attendance(absents)
        )
        error_label.configure(
            text=""
        )
        switch_window(
            attendance_window,
            grades_window
        )

    # FUNCTION: SUBMIT GRADES
    def submit_grades():
        nonlocal quiz_score, midterm_score, final_project_score
        try:
            quiz_score = float(
                quiz_entry.get()
            )
            midterm_score = float(
                midterm_entry.get()
            )
            final_project_score = float(
                final_project_entry.get()
            )
        except ValueError:
            grades_error_label.configure(
                text="Please enter valid numbers."
            )
            return


        # QUIZ VALIDATION
        if not 0 <= quiz_score <= 10:
            grades_error_label.configure(
                text="Quiz score must be between 0 and 10."
            )
            return

        # MIDTERM VALIDATION
        if not 0 <= midterm_score <= 100:
            grades_error_label.configure(
                text="Midterm score must be between 0 and 100."
            )
            return


        # FINAL PROJECT VALIDATION
        if not 0 <= final_project_score <= 100:
            grades_error_label.configure(
                text="Final Project score must be between 0 and 100."
            )
            return
        grades_error_label.configure(
            text=""
        )
        show_edit_window()

    # FUNCTION: EDIT WINDOW
    def show_edit_window():
        # Clear edit window
        for widget in edit_window.winfo_children():
            widget.destroy()
        edit_frame = ctk.CTkScrollableFrame(
            edit_window
        )
        edit_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )
        ctk.CTkLabel(
            edit_frame,
            text="Review Your Information",
            font=("Arial", 18, "bold")
        ).pack(
            pady=10
        )

        # STUDENT INFORMATION
        info_text = (
            f"Name: {get_name.get()}\n"
            f"Attendance: {attendance}/38 "
            f"({att_percentage:.2f}%)\n"
            f"Quiz Score: {quiz_score}/10\n"
            f"Midterm Score: {midterm_score}/100\n"
            f"Final Project Score: {final_project_score}/100"
        )
        ctk.CTkLabel(
            edit_frame,
            text=info_text,
            justify="left",
            font=("Arial", 12)
        ).pack(
            pady=20
        )
        ctk.CTkLabel(
            edit_frame,
            text="What would you like to edit?",
            font=("Arial", 12)
        ).pack(
            pady=10
        )

        # EDIT ATTENDANCE
        def edit_attendance():
            switch_window(
                edit_window,
                attendance_window
            )
            absents_entry.delete(
                0,
                "end"
            )

        # EDIT GRADES
        def edit_quiz():
            switch_window(
                edit_window,
                grades_window
            )
            quiz_entry.delete(
                0,
                "end"
            )
            midterm_entry.delete(
                0,
                "end"
            )
            final_project_entry.delete(
                0,
                "end"
            )
        ctk.CTkButton(
            edit_frame,
            text="Edit Attendance",
            command=edit_attendance
        ).pack(
            pady=5
        )
        ctk.CTkButton(
            edit_frame,
            text="Edit Grades",
            command=edit_quiz
        ).pack(
            pady=5
        )

        # PROCEED TO RESULTS
        def proceed_to_results():
            switch_window(
                edit_window,
                results_window
            )
            show_results()
        ctk.CTkButton(
            edit_frame,
            text="Proceed to Results",
            command=proceed_to_results,
            fg_color="green"
        ).pack(
            pady=20
        )
        switch_window(
            grades_window,
            edit_window
        )

    # FUNCTION: SHOW RESULTS

    def show_results():
        # Clear previous results
        for widget in results_window.winfo_children():
            widget.destroy()
        results_frame = ctk.CTkScrollableFrame(
            results_window
        )
        results_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        # CALCULATE WEIGHTED SCORE
        quiz_percentage = (
            quiz_score / 10
        ) * 100
        weighted_score = (
            (att_percentage * 0.10)
            + (quiz_percentage * 0.20)
            + (midterm_score * 0.30)
            + (final_project_score * 0.40)
        )

        # GET AI PREDICTION
        student_data = pd.DataFrame({
            "Attendance": [attendance],
            "Quiz": [quiz_score],
            "Midterm": [midterm_score],
            "Final Project": [final_project_score]
        })


        prediction = model.predict(
            student_data
        )[0]

        # GET COLORS
        attendance_color = get_grade_color(
            att_percentage
        )
        quiz_color = get_grade_color(
            quiz_percentage
        )
        midterm_color = get_grade_color(
            midterm_score
        )
        final_color = get_grade_color(
            final_project_score
        )
        weighted_color = get_grade_color(
            weighted_score
        )

        # PREDICTION COLOR
        if prediction == "Excellent":
            prediction_color = "green"
        elif prediction == "Good":
            prediction_color = "yellow"
        elif prediction == "At Risk":
            prediction_color = "red"
        else: # Average
            prediction_color = "yellow"

        # STUDENT INFORMATION TITLE
        ctk.CTkLabel(
            results_frame,
            text="STUDENT INFORMATION",
            font=("Arial", 18, "bold")
        ).pack(
            pady=(10, 20)
        )

        # NAME
        name_frame = ctk.CTkFrame(
            results_frame,
            fg_color="transparent"
        )
        name_frame.pack(
            pady=3
        )
        ctk.CTkLabel(
            name_frame,
            text="Name:",
            font=("Arial", 11, "bold")
        ).pack(
            side="left"
        )
        ctk.CTkLabel(
            name_frame,
            text=f" {get_name.get()}",
            font=("Arial", 11, "italic")
        ).pack(
            side="left"
        )

        # ATTENDANCE
        attendance_frame = ctk.CTkFrame(
            results_frame,
            fg_color="transparent"
        )
        attendance_frame.pack(
            pady=3
        )
        ctk.CTkLabel(
            attendance_frame,
            text="Attendance:",
            font=("Arial", 11, "bold")
        ).pack(
            side="left"
        )
        ctk.CTkLabel(
            attendance_frame,
            text=f" {attendance}/38",
            font=("Arial", 11)
        ).pack(
            side="left"
        )
        ctk.CTkLabel(
            attendance_frame,
            text=f" ({att_percentage:.2f}%)",
            font=("Arial", 11, "bold"),
            text_color=attendance_color
        ).pack(
            side="left"
        )

        # QUIZ
        quiz_frame = ctk.CTkFrame(
            results_frame,
            fg_color="transparent"
        )
        quiz_frame.pack(
            pady=3
        )
        ctk.CTkLabel(
            quiz_frame,
            text="Quiz Score:",
            font=("Arial", 11, "bold")
        ).pack(
            side="left"
        )
        ctk.CTkLabel(
            quiz_frame,
            text=f" {quiz_score:.2f}/10",
            font=("Arial", 11)
        ).pack(
            side="left"
        )
        ctk.CTkLabel(
            quiz_frame,
            text=f" ({quiz_percentage:.2f}%)",
            font=("Arial", 11, "bold"),
            text_color=quiz_color
        ).pack(
            side="left"
        )

        # MIDTERM
        midterm_frame = ctk.CTkFrame(
            results_frame,
            fg_color="transparent"
        )
        midterm_frame.pack(
            pady=3
        )
        ctk.CTkLabel(
            midterm_frame,
            text="Midterm Score:",
            font=("Arial", 11, "bold")
        ).pack(
            side="left"
        )
        ctk.CTkLabel(
            midterm_frame,
            text=f" {midterm_score:.2f}/100",
            font=("Arial", 11)
        ).pack(
            side="left"
        )
        ctk.CTkLabel(
            midterm_frame,
            text=f" ({midterm_score:.2f}%)",
            font=("Arial", 11, "bold"),
            text_color=midterm_color
        ).pack(
            side="left"
        )

        # FINAL PROJECT
        final_frame = ctk.CTkFrame(
            results_frame,
            fg_color="transparent"
        )
        final_frame.pack(
            pady=3
        )
        ctk.CTkLabel(
            final_frame,
            text="Final Project Score:",
            font=("Arial", 11, "bold")
        ).pack(
            side="left"
        )
        ctk.CTkLabel(
            final_frame,
            text=f" {final_project_score:.2f}/100",
            font=("Arial", 11)
        ).pack(
            side="left"
        )
        ctk.CTkLabel(
            final_frame,
            text=f" ({final_project_score:.2f}%)",
            font=("Arial", 11, "bold"),
            text_color=final_color
        ).pack(
            side="left"
        )
 
        # WEIGHTED OVERALL SCORE
        weighted_frame = ctk.CTkFrame(
            results_frame,
            fg_color="transparent"
        )
        weighted_frame.pack(
            pady=(8, 20)
        )
        ctk.CTkLabel(
            weighted_frame,
            text="Weighted Overall Score:",
            font=("Arial", 11, "bold")
        ).pack(
            side="left"
        )
        ctk.CTkLabel(
            weighted_frame,
            text=f" {weighted_score:.2f}%",
            font=("Arial", 11, "bold"),
            text_color=weighted_color
        ).pack(
            side="left"
        )

        # AI ANALYSIS TITLE
        ctk.CTkLabel(
            results_frame,
            text="AI ANALYSIS",
            font=("Arial", 18, "bold")
        ).pack(
            pady=(10, 20)
        )

        # PREDICTION
        prediction_frame = ctk.CTkFrame(
            results_frame,
            fg_color="transparent"
        )
        prediction_frame.pack(
            pady=5
        )
        ctk.CTkLabel(
            prediction_frame,
            text="Predicted Performance:",
            font=("Arial", 12, "bold")
        ).pack(
            side="left"
        )
        ctk.CTkLabel(
            prediction_frame,
            text=f" {prediction}",
            font=("Arial", 12, "bold"),
            text_color=prediction_color
        ).pack(
            side="left"
        )

        # CUSTOM MESSAGE
        if prediction == "Excellent":
            message = (
                "Great job! Your performance is excellent!"
            )
        elif prediction == "Average":
            message = (
                "Your performance is average. "
                "There is room for improvement."
            )
        else: # At Risk
            message = (
                "Your current performance places you at risk.\n"
                "Consider improving your attendance and grades."
            )
        ctk.CTkLabel(
            results_frame,
            text=message,
            justify="center",
            font=("Arial", 11),
            text_color="white"
        ).pack(
            pady=15
        )

        # DISCLAIMER
        disclaimer_text = (
            "Disclaimer: AI predictions may be inaccurate.\n"
            "Results are based on the available training data "
            "and may not\n"
            "always accurately reflect actual student performance.\n"
            "If the prediction is questionable, please BLAME the coders."
        )
        ctk.CTkLabel(
            results_frame,
            text=disclaimer_text,
            justify="center",
            font=("Arial", 9),
            text_color="gray"
        ).pack(
            pady=20
        )

        # RESTART
        def restart():
            get_name.set("")
            quiz_entry.delete(
                0,
                "end"
            )
            midterm_entry.delete(
                0,
                "end"
            )
            final_project_entry.delete(
                0,
                "end"
            )
            absents_entry.delete(
                0,
                "end"
            )
            switch_window(
                results_window,
                welcome_window
            )
            name_entry.focus()
        ctk.CTkButton(
            results_frame,
            text="Start Over",
            command=restart,
            fg_color="blue"
        ).pack(
            pady=20
        )

    # WELCOME WINDOW
    welcome_window.pack(
        fill="both",
        expand=True
    )
    ctk.CTkLabel(
        welcome_window,
        text="Welcome to the Student Performance Tracker!",
        font=("Arial", 16, "bold")
    ).pack(
        pady=(40, 20)
    )
    ctk.CTkLabel(
        welcome_window,
        text=(
            "This program will help you track and "
            "analyze student performance data."
        ),
        font=("Arial", 12)
    ).pack(
        pady=10
    )

    # NAME LABEL
    ctk.CTkLabel(
        welcome_window,
        text="Please enter your name:",
        font=("Arial", 12, "bold")
    ).pack(
        pady=(20, 5)
    )

    # NAME ENTRY
    name_entry = ctk.CTkEntry(
        welcome_window,
        placeholder_text="Enter Name",
        textvariable=get_name,
        width=300
    )
    name_entry.pack(
        pady=10
    )

    # ENTER BUTTON
    ctk.CTkButton(
        welcome_window,
        text="Enter",
        command=switch_window_1
    ).pack(
        pady=20
    )

    # WELCOME WINDOW 2
    name_label = ctk.CTkLabel(
        welcome_window_2,
        text="",
        font=("Arial", 18, "bold")
    )
    intro_label = ctk.CTkLabel(
        welcome_window_2,
        text="",
        font=("Arial", 12)
    )
    name_label.pack(
        pady=50
    )

    intro_label.pack()

    # ATTENDANCE WINDOW
    ctk.CTkLabel(
        attendance_window,
        text="Attendance Information",
        font=("Arial", 16, "bold")
    ).pack(
        pady=20
    )
    ctk.CTkLabel(
        attendance_window,
        text="We have a total of 38 sessions.",
        font=("Arial", 12)
    ).pack(
        pady=10
    )
    ctk.CTkLabel(
        attendance_window,
        text="How many sessions have you missed?",
        font=("Arial", 12)
    ).pack(
        pady=10
    )
    absents_entry.pack(
        pady=20
    )
    error_label = ctk.CTkLabel(
        attendance_window,
        text="",
        text_color="red",
        font=("Arial", 10)
    )
    error_label.pack(
        pady=10
    )
    ctk.CTkButton(
        attendance_window,
        text="Enter",
        command=submit_absences
    ).pack(
        pady=20
    )

    # GRADES WINDOW
    ctk.CTkLabel(
        grades_window,
        text="Grade Information",
        font=("Arial", 16, "bold")
    ).pack(
        pady=20
    )
    ctk.CTkLabel(
        grades_window,
        text=(
            "We had a quiz, a midterm exam, "
            "and a final project."
        ),
        font=("Arial", 12)
    ).pack(
        pady=10
    )
    ctk.CTkLabel(
        grades_window,
        text="Please enter your scores for each.",
        font=("Arial", 12)
    ).pack(
        pady=10
    )

    # QUIZ
    ctk.CTkLabel(
        grades_window,
        text="Quiz Score (0-10):",
        font=("Arial", 11)
    ).pack(
        pady=5
    )
    quiz_entry.pack(
        pady=5
    )

    # MIDTERM

    ctk.CTkLabel(
        grades_window,
        text="Midterm Score (0-100):",
        font=("Arial", 11)
    ).pack(
        pady=5
    )
    midterm_entry.pack(
        pady=5
    )

    # FINAL PROJECT
    ctk.CTkLabel(
        grades_window,
        text="Final Project Score (0-100):",
        font=("Arial", 11)
    ).pack(
        pady=5
    )
    final_project_entry.pack(
        pady=5
    )
    grades_error_label = ctk.CTkLabel(
        grades_window,
        text="",
        text_color="red",
        font=("Arial", 10)
    )
    grades_error_label.pack(
        pady=10
    )
    ctk.CTkButton(
        grades_window,
        text="Submit",
        command=submit_grades
    ).pack(
        pady=20
    )

    # ENTER KEY CONTROLS
    name_entry.bind(
        "<Return>",
        lambda event: switch_window_1()
    )
    absents_entry.bind(
        "<Return>",
        lambda event: submit_absences()
    )
    quiz_entry.bind(
        "<Return>",
        lambda event: submit_grades()
    )
    midterm_entry.bind(
        "<Return>",
        lambda event: submit_grades()
    )
    final_project_entry.bind(
        "<Return>",
        lambda event: submit_grades()
    )

    # START PROGRAM
    window.mainloop()

# PROGRAM ENTRY POINT
if __name__ == "__main__":
    main()
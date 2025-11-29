# -*- coding: utf-8 -*-
"""
Created on Fri May  9 11:20:46 2025

@author: HP
Citations:
    for how to calculate GPA: https://www.scholaro.com/gpa-calculator/
    for random color generator: https://www.geeksforgeeks.org/create-random-hex-color-code-using-python/
    how to print a text using the turtle library: https://codehs.com/documentation/new/python-turtle#docs-print
    how to add an image in turtle: https://m.youtube.com/watch?v=SeXgkASIQcA&pp=ygUSI3R1cnRsZXBob3Rvc3R1ZGlv
    
"""
import matplotlib.pyplot as plt
import random
import turtle


def collect_user_input():
    """
    Collects student name, number of courses, and information (course name, credits, percentage grade) 
    for each course. Handles invalid input using try-except blocks.

    Returns:
        name (str): Student's name.
        courses (list of dict): List of courses with course_name, credits, and grade.
    """
    courses = []
    try:
        name = input("What's your name? ")
        num_courses = int(input(f"{name}, how many classes are you taking this semester? "))
        
        for i in range(1, num_courses + 1):
            course_name = input(f"Enter the name of course {i}: ")
            
            while True:
                try:
                    credit = int(input(f"How many credits does {course_name} have? "))
                    if credit <= 0:
                        raise ValueError("Credit must be a positive integer.")
                    break
                except ValueError as e:
                    print(f"Invalid input: {e}. Please try again.")
                    
            while True:
                try:
                    grade = float(input(f"What is your grade (percentage) in {course_name}? "))
                    if not (0 <= grade <= 100):
                        raise ValueError("Grade must be between 0 and 100.")
                    break
                except ValueError as e:
                    print(f"Invalid input: {e}. Please try again.")
                    
            courses.append({"course_name": course_name, "credits": credit, "grade": grade})
    
    except Exception as e:
        print(f"Unexpected error during input collection: {e}")
        return None, []   #Return None for the student name, and an empty list for no collected courses

    return name, courses

def convert_grades_to_gpa(courses):
    """
    Converts each course's percentage grade to a GPA (0.0 to 4.0 scale) and modifies the course dictionary in place.

    Args:
        courses (list of dict): List of course dictionaries with raw percentage grades.
    """
    for course in courses:
        grade = course["grade"]
        if 94 <= grade <= 100:
            course["grade"] = 4.0
        elif 90 <= grade <= 93:
            course["grade"] = 3.7
        elif 87 <= grade <= 89:
            course["grade"] = 3.3
        elif 83 <= grade <= 86:
            course["grade"] = 3.0
        elif 80 <= grade <= 82:
            course["grade"] = 2.7
        elif 77 <= grade <= 79:
            course["grade"] = 2.3
        elif 73 <= grade <= 76:
            course["grade"] = 2.0
        elif 70 <= grade <= 72:
            course["grade"] = 1.7
        elif 67 <= grade <= 69:
            course["grade"] = 1.3
        elif 60 <= grade <= 66:
            course["grade"] = 1.0
        else:
            course["grade"] = 0.0

def calculate_gpa(courses):
    """
    Calculates the GPA based on the weighted average of grades.

    Args:
        courses (list of dict): List of course dictionaries with GPA-converted grades.

    Returns:
        float: The calculated GPA.
    """
    total_points = 0
    total_credits = 0
    
    for course in courses:
        credit = course["credits"]
        grade = course["grade"]
        total_credits += credit
        total_points += credit * grade
    
    if total_credits != 0:
        return total_points / total_credits 
    else:
        return 0.0

    

def plot_gpa_chart(courses):
    """
    Generates and displays a bar chart and pie chart of the GPA per course.

    Args:
        courses (list of dict): List of course dictionaries with GPA values.
    """
    course_list = [course["course_name"] for course in courses]
    grade_list = [course["grade"] for course in courses]
    colours = ["#" + ''.join(random.choices('0123456789ABCDEF', k=6)) for _ in courses]  # line from external source

    plt.figure(figsize=(12, 6))

    # Bar chart
    plt.subplot(1, 2, 1)
    plt.title('Individual Course Performance')
    plt.xlabel("Courses")
    plt.ylabel("GPA Per course (0-4.0)")
    plt.ylim(0, 4.0)
    plt.bar(course_list, grade_list, color=colours)

    # Pie chart
    plt.subplot(1, 2, 2)
    plt.title('Grade Distribution')
    plt.pie(grade_list, labels=course_list, shadow=True, colors=colours)
    plt.legend(title="Course list")

    plt.tight_layout()
    plt.show()
    


def make_certificate(name, gpa):
    """
    Creates a GPA certificate using the turtle graphics library, 
    including the Whitman College logo at the top corners.

    Args:
        name (str): The student's full name.
        gpa (float): The GPA to be displayed.
    """
    # Setup turtle screen
    screen = turtle.Screen()
    screen.setup(width=1000, height=700)
    screen.bgcolor("beige")
    screen.title("Whitman College GPA Certificate")
    
    # Create border for decoration and draw text
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)

    # Draw golden border
    pen.color("gold")
    pen.pensize(65)
    pen.penup()
    pen.goto(-450, 300)
    pen.pendown()
    for _ in range(2):
        pen.forward(900)
        pen.right(90)
        pen.forward(600)
        pen.right(90)
    pen.penup()

    # Register logo images (must be GIF format)
    screen.addshape("whitman_logo_left.gif")
    screen.addshape("whitman_logo_right.gif")

    # Place left logo
    left_logo = turtle.Turtle()
    left_logo.penup()
    left_logo.goto(-440 + 40, 290 - 40)
    left_logo.shape("whitman_logo_left.gif")
    left_logo.stamp()

    # Place right logo
    right_logo = turtle.Turtle()
    right_logo.penup()
    right_logo.goto(440 - 40, 290 - 40)
    right_logo.shape("whitman_logo_right.gif")
    right_logo.stamp()



    # Title
    pen.color("blue")
    pen.goto(0, 200)
    pen.write("Whitman College GPA Certificate", align="center", font=("Garamond", 30, "bold", "italic"))

    # Body text
    pen.color("black")
    message = (f"This certificate attests that the student\n\n"
               f"{name}\n\nhas completed the semester with a\n"
               f"Grade Point Average (GPA) of {gpa:.2f}.")
    pen.goto(0, -60)
    pen.write(message, align="center", font=("Times New Roman", 25, "normal"))

    # Signature areas
    pen.goto(-400, -200)
    pen.write("______________________", align="left", font=("Times New Roman", 14, "normal"))
    pen.goto(-400, -230)
    pen.write("Dean of Students", align="left", font=("Times New Roman", 14, "italic"))

    pen.goto(200, -200)
    pen.write("______________________", align="left", font=("Times New Roman", 14, "normal"))
    pen.goto(200, -230)
    pen.write("Major Advisor", align="left", font=("Times New Roman", 14, "italic"))

    # Wait for click to close
    screen.exitonclick()


def main():
    """
    Main function to run the GPA calculation and visualization program.
    """
    name, courses = collect_user_input()
    if not courses:
        print("No course data collected. Exiting.")
        return
    
    convert_grades_to_gpa(courses)
    gpa = calculate_gpa(courses)

    print(f"\n{name}, your GPA for this semester is: {gpa}")
    plot_gpa_chart(courses)
    make_certificate(name, gpa)

if __name__ == "__main__":
    main()


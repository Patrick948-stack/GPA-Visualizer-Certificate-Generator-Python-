from gpa.calculator import convert_grades_to_gpa, calculate_gpa
from gpa.visualizer import plot_gpa_chart
from gpa.certificate import make_certificate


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


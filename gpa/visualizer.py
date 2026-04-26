import matplotlib.pyplot as plt
import random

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
    plt.ylim(0, 4.5)
    plt.bar(course_list, grade_list, color=colours)

    # Pie chart
    grade_weight_list = []
    credit_list = [course["credits"] for course in courses]
    total_credits = sum(credit_list)
    for i in range(len(credit_list)):
        credit = credit_list[i]
        grade = grade_list[i]
        grade_weight_list.append(credit * grade/total_credits)


    
    plt.subplot(1, 2, 2)
    plt.title('Grade Weight Per Course')
    plt.pie(grade_weight_list, labels=course_list, shadow=True, colors=colours)
    plt.legend(title="Course weight")

    plt.tight_layout()
    plt.show()
    


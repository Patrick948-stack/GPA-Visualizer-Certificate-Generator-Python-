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


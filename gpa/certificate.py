import turtle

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



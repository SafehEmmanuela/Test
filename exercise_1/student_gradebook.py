def display_menu():
    print("Gradebook menu")
    print("1.Add new student")
    print("2.Add grade to existing student")
    print("3.View student average and letter grade")
    print("4.Display class statistics")
    print("5.Exit")

def letter_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"
def calculate_average(grades):
    class_average= sum(grades)/ len(grades)
# while True:
    display_menu()
    choice= input("Choose an input between (1-5) ")

gradebook = {
    "name": "Safeh Emma"
}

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
while True:
    display_menu()
    choice= input("Choose an input between (1-5) ")

    if choice == "1":
        name= input("Enter student name: ")
        if name in gradebook:
            print("Student already exists.")
        else:
            # store the name in an empty list
            gradebook[name]=[]
            print(f"STudent {name} has been succesfully added.")

    elif  choice == "2":
        name= input("Enter student name: ")
        if name in gradebook:
            try:
                grade=float(input("Enter grade of student: "))
                if 0<= grade <=100:
                    gradebook[name].append(grade)
                else:
                    print(f"Grade {grade} added to {name}")
            except ValueError:
                print("Inalid input please enter a number")
        else:
            print("Student not found") 
    elif choice == "3":
        name= input("Enter name of student")
        if name in gradebook:
            grades= gradebook[name]
            if not grades:
                print("No grades recorded yet. ")
            else: 
                avg = calculate_average(grades)
                letter = letter_grade(avg)
                print(f"{name}'s average: {avg}: {letter}")
        else:
                print("Student not found")

    elif choice == "4":
        if not gradebook:
            print(" No students in gradebook.")
        else:
            all_averages = {name: calculate_average(grades) for name, grades in gradebook.items() if grades}
            if not all_averages:
                print(" No grades entered yet.")
                continue
            class_avg = sum(all_averages.values()) / len(all_averages)
            top_student = max(all_averages, key=all_averages.get)
            low_student = min(all_averages, key=all_averages.get)
            print(f" Class average: {class_avg:.2f}")
            print(f" Highest: {top_student} ({all_averages[top_student]:.2f})")
            print(f" Lowest: {low_student} ({all_averages[low_student]:.2f})")

    elif choice == "5":
        print("Exiting Gradebook. Goodbye!")
        break

    else:
        print("Invalid option. Please choose 1-5.")



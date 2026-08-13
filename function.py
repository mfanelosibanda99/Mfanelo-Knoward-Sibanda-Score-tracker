# for i in range (2 ):
#     print("hello")
#     print    ("hie")  
#     print   ("salibonani")
#     print     ("makadini")

# count = 1

# while count <= 5:
#     print(count)
#     count -= 1
#     if count == -20:
#         break

# try:
#     age = int(input("enter age"))
#     print("your age is", age , ("years old"))
# except:
#     print("please enter a valid number")

# while True:
#     try:
#        int(input("Enter number greater than 10::"))
       
#        if int > 10:
#         print("Correct, Number approved")
        
#        else:
#         print("Number must be above 10, Try again")
        
#     except ValueError:
#         print("Invalid input, Enter a valid number")

# task = ""

# def To_do_list():
#     global task
#     task = input("Enter your task: ")
#     print("\nYour task [", task, "] is successfully added")
    
    


# def list_feedback():
#     global task

#     feedback = input("Is task done? [Yes/No]: ")

#     if feedback.lower() == "yes":
#         print("\nGood Job,", task , "is DONE")

#         choice = input("\nDo you want to edit the task? [Yes/No]: ")

#         if choice.lower() == "yes":
#             task = input("\nEnter the new task: ")
#             print("Task updated to:", task , "Successfully")

#         else:
#             print("Task remains:", task)

#     elif feedback.lower() == "no":
#         print("\nComplete" , task , "to procced")

#     else:
#         print("Invalid answer. Please enter Yes or No.")
        
        
        
        
# while True:
#     print("\n1. To_do_list : ")
#     print("2. list_feedback : ")
#     print("3. Exit:")
    
#     try:
#         select = int(input("Select your choice : "))
        
#         if select == 1:
#             To_do_list()
            
#         elif select == 2:
#             list_feedback()
            
#         elif select == 3:
#             print("Goodbye Mr Mfae")
#             break
            
#         else:
#             print("Invalid choice. Select 1,2 or 3")
            
#     except ValueError:
#         print("Enter numbers only")

# student = {
#     "Name": "Mfanelo",
#     "Age": 20,
#     "Marks": 85
# }

# print("Student")
# print(student)

# student["Marks"] = 92

# student["Course"] = "Software Development"


# print("\nUpdated Student Profile")
# for key, value in student.items():
#     print(key, ":", value)        
          

# cart = []

# def add_item():

#     while True:
        
#         item = input("Enter item to add :: ")
#         print(item, " has been added to your cart.\n")
        
#         if item in cart:
#          print(item, "is already in your cart.")
         
#         else:
#          cart.append(item)
#          print(item, "has been added to your cart.")

#         answer = input("Add another item? (yes/no) ::\n ")

#         if answer.lower() == "yes":
#             continue    

#         elif answer.lower() == "no":
#             break     

#         else:
#             print("\n Invalid answer.")
#             break
    
# def remove_item():
    
#     item = input ("\n Enter item to remove. ::")
    
#     if item in cart:
#         cart.remove(item)
#         print(item, " has been removed. ")
#     else:
#         print("\n Sorry item not found in your cart.")
        
# while True:
#      print("\n===== CART =====\n")
#      print("1. Add Item")
#      print("2. Remove Item")
#      print("3. View Cart")
#      print("4. Exit \n")
         
#      try:
#         choice = int(input("Choose an option :: "))

#         if choice == 1:
#             add_item()

#         elif choice == 2:
#             remove_item()

#         elif choice == 3:
#             if len(cart) == 0:
#                 print("Your cart is empty.")
#             else:
#                 print("Items in your cart:")
#                 for item in cart:
#                     print("-", item)

#         elif choice == 4:
#             print("Great shopping Mfae !")
#             break

#         else:
#             print("\nPlease choose a number between 1 and 4.")

#      except ValueError:
#         print("\nInvalid input. Please enter a number.")
            

students = {} 


def display_welcome_message():
    print("=" * 20)
    print("   WELCOME TO THE STUDENT SCORE TRACKER")
    print("=" * 20)


def show_menu():
    print("\n-----------LOG IN MENU -----------")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Calculate Average")
    print("5. Highest Score")
    print("6. Lowest Score")
    print("7. Exit")
    print("-----------------------------")


def add_student():
    name = input("Enter student name: ").strip()
    if not name:
        print("Student name cannot be empty.")
        return
    if name in students:
        print(name, "already exists. Updating score ?...")
    try:
        score = float(input(f"Enter score for {name}: "))
    except ValueError:
        print("Invalid score. Please enter a number.")
        return
    students[name] = score
    print(f"Student '{name}' added with score {score}.")


def view_students():
    if not students:
        print("No students found. Please add a student first.")
        return
    print("\n--- Student List ---")
    for name, score in students.items():
        print(f"{name:<20} : {score}")


def search_student():
    if not students:
        print("No students found. Please add a student first.")
        return
    name = input("Enter student name to search: ").strip()
    if name in students:
        print(f"{name} : {students[name]}")
    else:
        print(f"Student '{name}' not found.")


def calculate_average():
    if not students:
        print("No students found. Please add a student first.")
        return
    average = sum(students.values()) / len(students)
    print(f"Average score of all students: {average:.2f}")


def highest_score():
    if not students:
        print("No students found. Please add a student first.")
        return
    name = max(students, key=students.get)
    print(f"Highest score: {name} with {students[name]}")


def lowest_score():
    if not students:
        print("No students found. Please add a student first.")
        return
    name = min(students, key=students.get)
    print(f"Lowest score: {name} with {students[name]}")
    
def pause():
    input("\nPress Enter to return to the main menu...")


def main():
    display_welcome_message()
    while True:
        show_menu()
        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            add_student()
            pause()
        elif choice == "2":
            view_students()
            pause()
        elif choice == "3":
            search_student()
            pause()
        elif choice == "4":
            calculate_average()
            pause()
        elif choice == "5":
            highest_score()
            pause()
        elif choice == "6":
            lowest_score()
            pause()
        elif choice == "7":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 7.")
            pause()


if __name__ == "__main__":
    main()
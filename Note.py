from pathlib import Path
print("""Terminal Note""")

def note_making():
    note = input("> ")
    file = input("Save as: ")
    file = file + ".txt"
    save = open((file),"a")
    save.write(note)
    save.close()

def delete():
    file = input("What is the name of the file you want to delete: ")
    del(file)

def view_notes():
    dir  = Path("Terminal_Note")
    for file in dir.glob("*.txt"):
        print(file)


def main_choice():
    while True:
        
        print("\nWhat do you want to do? ")
        print("1. Write a note")
        print("2. Delete a note")
        print("3. View the list of notes\n")
        user_choice = input("Choose: ")
        if user_choice == "1":
            note_making()
        elif user_choice == "2":
            delete()
        elif user_choice == "3":
            print("\nFiles in folder:\n")
            view_notes()
            print()

main_choice()
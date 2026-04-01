def add_note():
    title = input("Enter note title: ")
    content = input("Enter note content: ")
    
    with open("my_notes.txt", "a") as file:
        file.write(f"\nTitle: {title}\n")
        file.write(f"Content: {content}\n")
        file.write("-" * 30 + "\n")
    
    print("Note saved successfully!")


def view_notes():
    try:
        with open("my_notes.txt", "r") as file:
            data = file.read()
            
            if data.strip() == "":
                print("No notes found.")
            else:
                print("\nYour Notes:\n")
                print(data)

    except FileNotFoundError:
        print("No notes file found yet.")


def delete_notes():
    confirm = input("Are you sure you want to delete all notes? (y/n): ").lower()
    
    if confirm == "y":
        open("my_notes.txt", "w").close()
        print("All notes cleared!")
    else:
        print("Cancelled.")


while True:
    print("\nNotes Saver Menu")
    print("1. Create Note")
    print("2. Read Notes")
    print("3. Clear Notes")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_note()

    elif choice == "2":
        view_notes()

    elif choice == "3":
        delete_notes()

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")

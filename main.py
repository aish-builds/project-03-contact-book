contacts = {}

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email id: ")
    contacts[name] = {"phone": phone, "email": email}
    print("Contact added! ✓")

def search_contact():
    name_to_search = input("Enter name to search: ")
    if name_to_search in contacts:
        phone = contacts[name_to_search]['phone']
        email = contacts[name_to_search]['email']
        print("═══════════════════════════════")
        print(f"Name:     {name_to_search}")
        print(f"Phone:    {phone}")
        print(f"Email:    {email}")
        print("═══════════════════════════════")
    else:
        print("No such contact available in the database.")

def display_contacts():
    if not contacts:
        print("No contacts yet.")
    else:
        print("═══════════════════════════════")
        print("         ALL CONTACTS          ")
        print("═══════════════════════════════")
        for name, details in contacts.items():
            print(f"{name} {details['phone']} {details['email']}")
        print("═══════════════════════════════")

def delete_contact():
    name_to_delete = input("Enter name to delete: ")
    if name_to_delete in contacts:
        del contacts[name_to_delete]
        print(f"{name_to_delete} has been deleted. ✓")
    else:
        print("No such contact available in the database.")

while True:
    print("═══════════════════════════════")
    print("        CONTACT BOOK           ")
    print("═══════════════════════════════")
    print("1. Add contact ")
    print("2. Search contact ")
    print("3. Display all contacts ")
    print("4. Delete contact ")
    print("5. Exit ")
    print("═══════════════════════════════ ")

    choice = input("Choose an option: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        search_contact()
    elif choice == "3":
        display_contacts()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")

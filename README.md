# Contact Book

A Python CLI app that lets you manage contacts from your terminal. 
Add, search, display, and delete contacts in an interactive menu-driven interface.

## Demo
═══════════════════════════════
        CONTACT BOOK           
═══════════════════════════════
1. Add contact 
2. Search contact 
3. Display all contacts 
4. Delete contact 
5. Exit 
═══════════════════════════════ 
Choose an option: 1
Enter name: Aishwarya
Enter phone number: 0561234567
Enter email id: aish@gmail.com
Contact added! ✓
═══════════════════════════════
        CONTACT BOOK           
═══════════════════════════════
1. Add contact 
2. Search contact 
3. Display all contacts 
4. Delete contact 
5. Exit 
═══════════════════════════════ 
Choose an option: 2
Enter name to search: Aishwarya
═══════════════════════════════
Name:     Aishwarya
Phone:    0561234567
Email:    aish@gmail.com
═══════════════════════════════
═══════════════════════════════
        CONTACT BOOK           
═══════════════════════════════
1. Add contact 
2. Search contact 
3. Display all contacts 
4. Delete contact 
5. Exit 
═══════════════════════════════ 
Choose an option: 3
═══════════════════════════════
         ALL CONTACTS          
═══════════════════════════════
Aishwarya 0561234567 aish@gmail.com
═══════════════════════════════
═══════════════════════════════
        CONTACT BOOK           
═══════════════════════════════
1. Add contact 
2. Search contact 
3. Display all contacts 
4. Delete contact 
5. Exit 
═══════════════════════════════ 
Choose an option: 4
Enter name to delete: Aishwarya
Aishwarya has been deleted. ✓
═══════════════════════════════
        CONTACT BOOK           
═══════════════════════════════
1. Add contact 
2. Search contact 
3. Display all contacts 
4. Delete contact 
5. Exit 
═══════════════════════════════ 
Choose an option: 5
Goodbye!

## Features
- Add contacts with name, phone number, and email
- Search for a contact by name
- Display all saved contacts in a formatted table
- Delete a contact by name
- Handles edge cases — searching or deleting contacts that don't exist
- Gracefully handles empty contact book

## Tech Stack
- Python 3.13

## How to Run
1. Clone the repo
```bash
   git clone git@github.com:aish-builds/project-03-contact-book.git
```
2. Navigate into the folder
```bash
   cd project-03-contact-book
```
3. Run the program
```bash
   python main.py
```

## What I Learned
- Nested dictionaries — storing structured data with a dictionary of dictionaries
- Menu-driven programs using while loops and conditional branching
- Accessing and modifying nested dictionary values
- Defensive programming — checking if a key exists before accessing or deleting it

## Author
Aishwarya Kumaran — [GitHub](https://github.com/aish-builds)
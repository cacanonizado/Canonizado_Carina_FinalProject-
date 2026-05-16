------------------------------
    LOST AND FOUND SYSTEM
------------------------------
Submitted by: Carina P. Canonizado
SectionL BSCS 1B

=== PROJECT DESCRIPTION: ===
 This project is a Command-Line Interface (CLI) based Lost and Found Management System developed using Python. It allows users to report lost and found items, view records, delete records, and automatically match similar items using stored data in JSON format.

=== RUN THE PROGRAM: ===
python src/main.py

=== FEATURES: ===
- Add lost item records
- Add found item records
- View all saved records
- Match lost and found items
- Delete multiple selected records
- Save data using JSON file
- Simple CLI navigation system

=== TECHNOLOGIES USED: ===
- Python
- Object-Oriented Programming(OOP)
- JSON file handling
- File handling (OS module)

=== PROJECT STRUCTURE: ===
Canonizado_Carina_FinalProject/
│
├── src/
│  └── main.py
├── data/
│  └── records.json
├── README.md
└── screenshots/

=== SCREENSHOTS ===
- Main menu:                screenshots/Main_menu.png
- Add lost and found item:  screenshots/add_lost&found.png
- Match Result:             screenshots/Matches.png
- View Record:              screenshots/Records.png
- Delete Records:           screenshots/delete_record.png

=== VIDEO DEMONSTRATION ===
YouTube Link: https://youtu.be/wE6bnHKlUgE?si=cJY1V9bodnSWwAqb

=== HOW MY CODE WORKS ===
- The program starts by displaying a main menu in the terminal using a loop.
- The user selects an option (Add Lost Item, Add Found Item, View Records, Match Items, or Exit).
- When adding an item, the program collects user input and stores it as a Python object using a class.
- All records are saved and loaded using a JSON file for data persistence.
- The system compares lost and found items by checking item name and location to find matches.
- If both name and location are the same, the item is marked as "Matched".
- If only the item name matches but the location differs, it is marked as "Possible Match".
- The program continues running until the user chooses the Exit option.
import json
import os


class Record:
    """
    Represents a lost or found item record.
    """

    def __init__(self, status, item_name, owner_name, contact_number, last_seen="", where_found=""):
        self.status = status
        self.item_name = item_name
        self.owner_name = owner_name
        self.contact_number = contact_number
        self.last_seen = last_seen
        self.where_found = where_found

    def to_dict(self):
        return {
            "status": self.status,
            "item_name": self.item_name,
            "owner_name": self.owner_name,
            "contact_number": self.contact_number,
            "last_seen": self.last_seen,
            "where_found": self.where_found
        }


class LostAndFoundSystem:

    def __init__(self):
        self.filename = "data/records.json"
        self.records = []
        self.load_records()

    def load_records(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as file:
                    data = json.load(file)

                    self.records = [
                        Record(
                            r["status"],
                            r["item_name"],
                            r["owner_name"],
                            r["contact_number"],
                            r.get("last_seen", ""),
                            r.get("where_found", "")
                        )
                        for r in data
                    ]

            except json.JSONDecodeError:
                self.records = []

    def save_records(self):
        with open(self.filename, "w") as file:
            json.dump([r.to_dict() for r in self.records], file, indent=4)

    def add_record(self):
        print("\n========== ADD RECORD ==========")

        status = input("Enter Lost or Found: ").strip().title()

        if status not in ["Lost", "Found"]:
            print("Invalid input. Please enter only Lost or Found.")
            return

        item_name = input("Enter Item Name: ").strip()
        owner_name = input("Enter Your Name: ").strip()
        contact_number = input("Enter Your Contact Number: ").strip()

        last_seen = ""
        where_found = ""

        if status == "Lost":
            last_seen = input("Where was it last seen? ").strip()

        elif status == "Found":
            where_found = input("Where was it found? ").strip()

        new_record = Record(
            status,
            item_name,
            owner_name,
            contact_number,
            last_seen,
            where_found
        )

        self.records.append(new_record)
        self.save_records()

        print("Record added successfully!")

    def check_matches(self):
        """
        Improved matching system:
        - MATCHED = exact same location
        - POSSIBLE MATCH = similar or partial location match
        """

        print("\n========== MATCHES ==========")

        found_match = False

        for lost_item in self.records:
            if lost_item.status == "Lost":

                for found_item in self.records:
                    if found_item.status == "Found" and \
                       lost_item.item_name.lower() == found_item.item_name.lower():

                        lost_location = lost_item.last_seen.lower().strip()
                        found_location = found_item.where_found.lower().strip()

                        print("\n----------------------------")
                        print(f"Item Name: {lost_item.item_name}")

                        # EXACT MATCH
                        if lost_location and found_location and lost_location == found_location:
                            status = "MATCHED"

                        else:
                            # SIMPLE SIMILARITY CHECK (keyword overlap)
                            lost_words = set(lost_location.split())
                            found_words = set(found_location.split())

                            common_words = lost_words.intersection(found_words)

                            if len(common_words) > 0:
                                status = "POSSIBLE MATCH"
                            else:
                                status = "POSSIBLE MATCH"

                        print(f"STATUS: {status}")

                        print("\nLost By:")
                        print(f"Name: {lost_item.owner_name}")
                        print(f"Contact: {lost_item.contact_number}")
                        print(f"Last Seen: {lost_item.last_seen}")

                        print("\nFound By:")
                        print(f"Name: {found_item.owner_name}")
                        print(f"Contact: {found_item.contact_number}")
                        print(f"Where Found: {found_item.where_found}")

                        found_match = True

        if not found_match:
            print("No matches found.")

    def view_records(self):
        print("\n========== RECORDS ==========")

        if not self.records:
            print("No records available.")
            return

        for i, r in enumerate(self.records, start=1):
            print(f"\nRecord {i}")
            print("----------------------------")
            print(f"Status : {r.status}")
            print(f"Item   : {r.item_name}")
            print(f"Name   : {r.owner_name}")
            print(f"Contact: {r.contact_number}")

            if r.status == "Lost":
                print(f"Last Seen: {r.last_seen}")

            if r.status == "Found":
                print(f"Where Found: {r.where_found}")

    def delete_record(self):
        self.view_records()

        if not self.records:
            return

        try:
            record_input = input("\nEnter record numbers to delete (e.g. 1,3,5): ")

            record_numbers = [
                int(num.strip()) - 1
                for num in record_input.split(",")
            ]

            valid_indexes = sorted(
                set(i for i in record_numbers if 0 <= i < len(self.records)),
                reverse=True
            )

            if not valid_indexes:
                print("No valid record numbers entered.")
                return

            for i in valid_indexes:
                removed = self.records.pop(i)
                print(f"{removed.item_name} deleted successfully!")

            self.save_records()

        except ValueError:
            print("Please enter valid numbers only.")

    def run(self):
        while True:
            print("\n======================================")
            print("        LOST AND FOUND SYSTEM")
            print("======================================")
            print("1. Add Lost or Found Item")
            print("2. Check Matches")
            print("3. View Records")
            print("4. Delete Record")
            print("5. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.add_record()
            elif choice == "2":
                self.check_matches()
            elif choice == "3":
                self.view_records()
            elif choice == "4":
                self.delete_record()
            elif choice == "5":
                print("Program closed.")
                break
            else:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    app = LostAndFoundSystem()
    app.run()
from FM import FileManager

class ContactBook(FileManager):
    contacts = {}

    def __init__(self, address, mode):
        super().__init__(address, mode)
    # ------------------------------------------
    # Read information from file
    def bind(self):
        infoList = self.read(True)

        for item in infoList:
            item = item.strip()

            if item == "":
                continue

            tempList = item.split(",")
            key = tempList[0] + " " + tempList[1]

            self.contacts[key] = {
                "Phone": tempList[2],
                "City": tempList[3],
                "Type": tempList[4],
                "Note": tempList[5],
                "Search": int(tempList[6]) if len(tempList) > 6 else 0
            }
    # ------------------------------------------
    # Add new contact
    def Add(self):

        firstName = input("First Name: ")
        lastName = input("Last Name: ")
        phone = input("Phone: ")
        city = input("City: ")
        contactType = input("Type (Home/Work/Other): ")
        note = input("Note: ")

        key = firstName + " " + lastName

        self.contacts[key] = {
            "Phone": phone,
            "City": city,
            "Type": contactType,
            "Note": note,
            "Search": 0
        }

        print("Contact Added.")
    # ------------------------------------------
    # Delete contact
    def Delete(self):

        name = input("Enter full name: ")
        if name in self.contacts:
            del self.contacts[name]
            print("Contact Deleted.")
        else:
            print("Contact not found.")
    # ------------------------------------------
    # Edit contact
    def Edit(self):

        name = input("Enter full name: ")
        if name not in self.contacts:
            print("Contact not found.")
            return
        print("1. Phone")
        print("2. City")
        print("3. Type")
        print("4. Note")
        choice = input("What do you want to change? ")

        if choice == "1":
            self.contacts[name]["Phone"] = input("New Phone: ")
        elif choice == "2":
            self.contacts[name]["City"] = input("New City: ")
        elif choice == "3":
            self.contacts[name]["Type"] = input("New Type: ")
        elif choice == "4":
            self.contacts[name]["Note"] = input("New Note: ")
        else:
            print("Invalid choice.")
            return
        print("Contact Updated.")
    # ------------------------------------------
    # Search contact
    def Search(self):

        value = input("Search: ").lower()
        found = False
        for key, contact in self.contacts.items():
            text = (
                key + " " +
                contact["Phone"] + " " +
                contact["City"] + " " +
                contact["Type"] + " " +
                contact["Note"]
            )

            if value in text.lower():
                print("Name:", key)
                print("Phone:", contact["Phone"])
                print("City:", contact["City"])
                print("Type:", contact["Type"])
                print("Note:", contact["Note"])
                print("Search Count:", contact["Search"])
                print("-" * 40)
                contact["Search"] += 1
                found = True

        if not found:
            print("Contact not found.")
    # ------------------------------------------
    # Show search count
    def SearchCount(self):

        name = input("Enter full name: ")

        if name in self.contacts:
            print(
                "Search Count:",
                self.contacts[name]["Search"]
            )
        else:
            print("Contact not found.")
    # ------------------------------------------
    # Sort contacts
    def Sort(self):
        print("1. Name")
        print("2. Last Name")
        print("3. Phone")
        print("4. City")
        print("5. Type")
        print("6. Search Count")

        choice = input("Choose: ")

        if choice == "1":
            result = sorted(self.contacts.items())
        elif choice == "2":
            result = sorted(
                self.contacts.items(),
                key=lambda x: x[0].split()[1]
            )

        elif choice == "3":
            result = sorted(
                self.contacts.items(),
                key=lambda x: x[1]["Phone"]
            )
        elif choice == "4":
            result = sorted(
                self.contacts.items(),
                key=lambda x: x[1]["City"]
            )
        elif choice == "5":
            result = sorted(
                self.contacts.items(),
                key=lambda x: x[1]["Type"]
            )

        elif choice == "6":
            result = sorted(
                self.contacts.items(),
                key=lambda x: x[1]["Search"]
            )
        else:
            print("Invalid choice.")
            return

        for key, value in result:
            print(
                key,
                "| Phone:", value["Phone"],
                "| City:", value["City"],
                "| Type:", value["Type"],
                "| Note:", value["Note"]
            )
    # ------------------------------------------
    # Show contacts by type
    def ShowByType(self):
        contactType = input(
            "Enter Type (Home/Work/Other): "
        )
        count = 0
        for key, value in self.contacts.items():

            if value["Type"].lower() == contactType.lower():

                print(key)
                print("Phone:", value["Phone"])
                print("City:", value["City"])
                print("Note:", value["Note"])
                print("-" * 40)

                count += 1
        print("Total:", count)
    # ------------------------------------------
    # Show all contacts
    def __str__(self):

        for key, value in self.contacts.items():
            print(
                "Name:", key,
                "| Phone:", value["Phone"],
                "| City:", value["City"],
                "| Type:", value["Type"],
                "| Note:", value["Note"]
            )

        return "-" * 50
    # ------------------------------------------
    # Save
    def Write(self):
        self.write(self.contacts)
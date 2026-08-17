from ContactBook import ContactBook

def main():
    contacts = ContactBook("contacts.txt", "r+")
    contacts.bind()

    while True:

        print("""
1. Add Contact
2. Delete Contact
3. Edit Contact
4. Search Contact
5. Search Count
6. Sort Contacts
7. Show By Type
8. Show All
9. Save and Exit
""")

        choice = input("Choose: ")
        if choice == "1":
            contacts.Add()
        elif choice == "2":
            contacts.Delete()
        elif choice == "3":
            contacts.Edit()
        elif choice == "4":
            contacts.Search()
        elif choice == "5":
            contacts.SearchCount()
        elif choice == "6":
            contacts.Sort()
        elif choice == "7":
            contacts.ShowByType()
        elif choice == "8":
            print(contacts)
        elif choice == "9":
            contacts.Write()
            print("Saved.")
            break
        else:
            print("Invalid choice.")

main()
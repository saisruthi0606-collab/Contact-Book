import json
import os

FILE_NAME = "contacts.json"

def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

def add_contact():
    contacts = load_contacts()
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts(contacts)
    print("Contact added successfully!\n")

def view_contacts():
    contacts = load_contacts()
    if not contacts:
        print("No contacts found.\n")
        return

    for c in contacts:
        print(f"Name: {c['name']}, Phone: {c['phone']}, Email: {c['email']}")
    print()

def search_contact():
    name = input("Enter name to search: ")
    contacts = load_contacts()

    for c in contacts:
        if c["name"].lower() == name.lower():
            print("Contact found:")
            print(c)
            return

    print("Contact not found.\n")

def delete_contact():
    name = input("Enter name to delete: ")
    contacts = load_contacts()

    new_contacts = [c for c in contacts if c["name"].lower() != name.lower()]

    if len(new_contacts) == len(contacts):
        print("Contact not found.\n")
    else:
        save_contacts(new_contacts)
        print("Contact deleted successfully!\n")

def main():
    while True:
        print("===== Contact Book =====")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice\n")

if __name__ == "__main__":
    main()

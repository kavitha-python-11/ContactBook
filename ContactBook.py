import json
import os


class ContactBook:

    def __init__(self):
        self.contacts = {}
        self.filename = "contacts.json"
        self.load_contacts()

    # Load contacts from file
    def load_contacts(self):
        try:
            if os.path.exists(self.filename):
                with open(self.filename, "r") as file:
                    self.contacts = json.load(file)

        except (json.JSONDecodeError, OSError):
            print("Error loading contacts.")

    # Save contacts to file
    def save_contacts(self):
        try:
            with open(self.filename, "w") as file:
                json.dump(self.contacts, file, indent=4)

            print("Contacts saved successfully!")

        except OSError:
            print("Error saving contacts.")

    # Add new contact
    def add_contact(self):
        name = input("Enter Name: ").strip()
        phone = input("Enter Phone Number: ").strip()
        email = input("Enter Email: ").strip()

        if not name or not phone:
            print("Name and Phone are required!")
            return

        if name in self.contacts:
            print("Contact already exists!")
            return

        self.contacts[name] = {
            "phone": phone,
            "email": email
        }

        self.save_contacts()
        print("Contact added successfully!")

    # View all contacts
    def view_contacts(self):
        if not self.contacts:
            print("No contacts found!")
            return

        for name, details in self.contacts.items():
            print("\nName:", name)
            print("Phone:", details["phone"])
            print("Email:", details["email"])

    # Search contact
    def search_contact(self):
        name = input("Enter name to search: ").strip()

        for contact, details in self.contacts.items():
            if contact.lower() == name.lower():
                print("\nContact Found!")
                print("Name:", contact)
                print("Phone:", details["phone"])
                print("Email:", details["email"])
                return

        print("Contact not found!")

    # Update contact
    def update_contact(self):
        name = input("Enter name to update: ").strip()

        for contact in self.contacts:
            if contact.lower() == name.lower():

                phone = input("Enter new phone number: ").strip()
                email = input("Enter new email: ").strip()

                if phone:
                    self.contacts[contact]["phone"] = phone

                if email:
                    self.contacts[contact]["email"] = email

                self.save_contacts()
                print("Contact updated successfully!")
                return

        print("Contact not found!")

    # Delete contact
    def delete_contact(self):
        name = input("Enter name to delete: ").strip()

        for contact in self.contacts:
            if contact.lower() == name.lower():

                del self.contacts[contact]
                self.save_contacts()

                print("Contact deleted successfully!")
                return

        print("Contact not found!")


# Main Program
def main():

    book = ContactBook()

    while True:

        print("\n===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                book.add_contact()

            elif choice == 2:
                book.view_contacts()

            elif choice == 3:
                book.search_contact()

            elif choice == 4:
                book.update_contact()

            elif choice == 5:
                book.delete_contact()

            elif choice == 6:
                print("Thank you for using Contact Book!")
                break

            else:
                print("Invalid choice! Try again.")

        except ValueError:
            print("Please enter a valid number!")


if __name__ == "__main__":
    main()
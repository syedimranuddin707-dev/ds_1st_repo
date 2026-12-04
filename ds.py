class ContactManagement:
    def __init__(self):
        self.contacts = {}

    def add_contact(self, name, phone):
        self.contacts[name] = phone
        print("Contact added successfully!")

    def search_contact(self, name):
        print(self.contacts.get(name, "Contact not found"))

    def update_contact(self, name, phone):
        if name in self.contacts:
            self.contacts[name] = phone
            print("Contact updated!")
        else:
            print("Contact not found")

    def delete_contact(self, name):
        if name in self.contacts:
            del self.contacts[name]
            print("Contact deleted!")
        else:
            print("Contact not found")

    def display_contacts(self):
        for name, phone in self.contacts.items():
            print(name, ":", phone)


# Main Program
cm = ContactManagement()

cm.add_contact("Rahul", "9876543210")
cm.add_contact("Priya", "9876501234")

cm.display_contacts()

cm.search_contact("Rahul")
cm.update_contact("Rahul", "9123456780")
cm.delete_contact("Priya")

cm.display_contacts()
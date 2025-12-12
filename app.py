

def welcome_message(message):
    print(message)

def option_menu():
    options = ["1. Add a new contact", "2. Display contacts", "3. Update contacts", "4. Delete contacts", "5. Exit"]
    for option in options:
        print(option)


def add_contact(contact_name, contact_phone):
    contacts = {"name":contact_name, "phone":contact_phone }
    contact_list.append(contacts)
    return

def display_contacts(contacts):
    for index, contact in enumerate(contacts):
        print(f"{index + 1}. {contact["name"]} - {contact['phone']}")

def update_contacts(contact_index, contacts_list):
    index = contact_index - 1
    if index >= 0 and index < len(contacts_list):
        option_to_be_updated = input("Would you like to update the name, phone or both?")

        if option_to_be_updated == "name":
            contacts_list[index]["name"] = input("Type the name of the contact: ")
            return
        elif option_to_be_updated == "phone":
            contacts_list[index]["phone"] = input("Type the phone of the contact: ")
            return
        elif option_to_be_updated == "both":
            contacts_list[index]["name"] = input("Type the name of the contact: ")
            contacts_list[index]["phone"] = input("Type the phone of the contact: ")
            return
        else:
            print("Please enter a valid option")
            return
    else:
        print("Please enter a valid option")

def delete_contact(contact_index, contacts_list):
    index = contact_index - 1
    if index >= 0 and index < len(contact_list):
        option_to_be_deleted = input("Would you like to delete the contact?")
        if option_to_be_deleted == "yes":
            contacts_list.remove(contacts_list[index])
        else:
            return

contact_list = []

while True:
    welcome_message("Welcome To the Contact List\n")
    option_menu()
    user_choice = int(input("Select an option: "))

    if user_choice == 1:
        name = input("Enter contact name: ")
        phone = input("Enter contact phone number: ")
        add_contact(name, phone)

    elif user_choice == 2:
        display_contacts(contact_list)

    elif user_choice == 3:
        display_contacts(contact_list)
        contact_to_be_updated = int(input("\nEnter contact index to update: "))
        update_contacts(contact_to_be_updated, contact_list)

    elif user_choice == 4:
        display_contacts(contact_list)
        user_to_be_deleted = int(input("\nEnter contact index to delete: "))
        delete_contact(user_to_be_deleted, contact_list)

    elif user_choice == 5:
        break


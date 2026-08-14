

contacts = [{'name':'Sreeya','number':900000002,'gmail':'sreeyabindu24@gmail.com'},
          {'name':'Reeya','number':9111111117,'gmail':'bindusreeya85@gmail.com'},
          {'name':'Bindu','number':9222222223,'gmail':'252ta31524@ashokacollege.in'},]

def add_contacts(contacts):
    print("***Add contact details***")
    name = input("Add a name: ")
    try:
        number = int(input("Add number: "))
    except ValueError:
        print("Invalid number!")
        return contacts
    gmail = input("Add gmail: ")
    contacts.append({'name': name, 'number': number, 'gmail': gmail})
    print("Contact added successfully!")
    return contacts

def show_contacts(contacts):
    if not contacts:
        print("No contacts available!")
        return
    for contact in contacts:
        print(f"{contact['name']}: {contact['number']} - {contact['gmail']}")

def delete_contact(contacts, name):
    for contact in contacts:
        if contact['name'] == name:
            contacts.remove(contact)
            print(f"Contact '{name}' deleted successfully!")
            return True
    print(f"No contact named '{name}' found!")
    return False


def update_contact(contacts, name):
    for contact in contacts:
        if contact['name'] == name:
            new_name = input("Enter new name: ")
            contact['name'] = new_name
            print("Contact updated successfully!")
            return True
    print(f"No contact named '{name}' found!")
    return False



def open_contacts(contacts, name):
    for contact in contacts:
        if contact['name'] == name:
            print(f"Contact: {contact}")
            action = input("Enter 'u' - update, 'd' - delete: ")
            if action == 'u':
                update_contact(contacts, name)
            elif action == 'd':
                delete_contact(contacts, name)
            return
    print(f"Contact '{name}' not found!")

    
def search_contact(contacts,name):
    print("Searching...")
    for contact in contacts:
        if contact['name'] == name:
            print("Found!")
            print(contact)
            return True
    print(f"Contact '{name}' not found!")
    return False

while True:
    
    ## show all contactss

    
    action = input("Press 'a' - add contact\n'op' - open contacts for delete & update\n'o' - open contact\n's' - show contacts \n'u' -  update contact\n'se' - search contact\n'q' - quit : ")
    if action == 'a':
        ## add contact
        add_contacts(contacts)

    elif action == 'o':
        name = input("Enter name of the contact you want to open. ")        
        ## open contact
        open_contacts(contacts, name)
    elif action == 's':
        ## break
        show_contacts(contacts)
    elif action == 'u':
        update_contact(contacts,name)
    elif action == 'se':
        name=input("Enter name to search:")
        search_contact(contacts,name)
    elif action == 'q':
        exit()
    elif action == 'op':
        name=input("Enter name to search:")
        open_contacts(contacts,name)
    else:
        ## print incorrect choice
        print("Choice a valid choice!!")
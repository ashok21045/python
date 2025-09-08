contact = {}


def addContact(name, phone, email):
    contact[name] = {'phone': phone, 'email': email}
    print(f"Contact {name} added.")


def displayAllContacts():
    if contact:
        for name, details in contact.items():
            print(
                f"name: {name}, phone: {details['phone']}, email: {details['email']}")


def main():
    while True:
        print("\n contact Book Menu")
        print("1. add contact")
        print("2. Update contact")
        print("3. delete Contact")
        print("4. search contact")
        print("5. Display all contacts")
        print("6. Exit")

        try:
            choice = int(input("enter your choice"))
        except:
            print("Invalid input. please enter between 1 to 6 ")
            continue

        if choice == 1:
            name = input("enter your name")
            phone = input("enter your phone")
            email = input("enter your email")
            addContact(name, phone, email)

        elif choice == 5:
            displayAllContacts()


if __name__ == "__main__":
    main()

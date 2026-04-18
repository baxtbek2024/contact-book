contacts = {}

while True:
    cmd = input("add/show/exit: ")
    if cmd == "add":
        name = input("Name: ")
        phone = input("Phone: ")
        contacts[name] = phone
    elif cmd == "show":
        print(contacts)
    elif cmd == "exit":
        break

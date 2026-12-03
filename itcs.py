
while True:
    print("\n MAIN MENU")
    print("choices:")
    print("1. Print")
    print("2. Variables")
    print("3. Exit")

    choice = input("Enter your choice ---> ")

    if choice == "1":
        while True:
            print("\n PRINT MENU ")
            print("1. Simple Print")
            print("2. Print with Variables")
            print("3. Back to Main Menu")

            option = input("Choose a print type ---> ")

            if option == "1":
                print("Hello World!")

            elif option == "2":
                name = "Joshua G Pauyo"
                address = "brgy.pitipiwpiwwiwiw"
                age = "18"
                height = "177.66"
                weight = "54.1"
                isaBoy = True

                print("Hi my name is", name, ",i live at", address, ",my age is", age, "and i weight", weight, "i am ", height, "tall. Am i a boy?", isaBoy)

            elif option == "3":
                break

            else:
                print("Invalid choice!")

    elif choice == "2":
        while True:
            print("\n VARIABLES ")
            print("1. String")
            print("2. Integer")
            print("3. Float")
            print("4. Boolean")
            print("5. Back to Main Menu")

            option = input("Choose a variable type ---> ")

            if option == "1":
                name = "Joshua G Pauyo"
                address = "brgy.pitipiwpiwwiwiw"
                print("String:", name)
                print("String:", address)

            elif option == "2":
                age = "18"
                print("Integer:", age)

            elif option == "3":
                height = "177.66"
                weight = "54.1"
                print("Float:", height)
                print("Float:", weight)

            elif option == "4":
                isaBoy = True
                print("Boolean:", isaBoy)

            elif option == "5":
                break

            else:
                print("Invalid choice!")

    elif choice == "3":
        break

    else:
        print("Choice not found try again.")

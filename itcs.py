while True:
    print("\n===== MAIN MENU =====")
    print("Options:")
    print("1. Print")
    print("2. Variables")
    print("3. Exit")

    choice = input("Enter your choice ---> ")

    if choice == "1":
        while True:
            print("\n===== PRINT MENU =====")
            print("1. Simple Print")
            print("2. Print Multiple Values")
            print("3. Print with Variables")
            print("4. Back to Main Menu")

            option = input("Choose a print type ---> ")

            if option == "1":
                print("Hello World!")

            elif option == "2":
                print("Hello", "World", 123)

            elif option == "3":
                name = "Joshua"
                print("My name is", name)

            elif option == "4":
                break

            else:
                print("Invalid choice!")

    elif choice == "2":
        while True:
            print("\n===== VARIABLES MENU =====")
            print("1. String")
            print("2. Integer")
            print("3. Float")
            print("4. Boolean")
            print("5. Back to Main Menu")

            option = input("Choose a variable type ---> ")

            if option == "1":
                name = "Joshua"
                print("String:", name)

            elif option == "2":
                age = 18
                print("Integer:", age)

            elif option == "3":
                price = 99.50
                print("Float:", price)

            elif option == "4":
                is_student = True
                print("Boolean:", is_student)

            elif option == "5":
                break

            else:
                print("Invalid choice!")

    elif choice == "3":
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice! Please try again.")
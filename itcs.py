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
                print("\n SIMPLE PRINT ")
                print("Print is use for words, numbers and messages in the screen.")
                print("Always use quotation when printing a text.")
                print("\nExample:")
                print('print("Hello World")')
                print("\nOutput:")
                print("Hello World")

            elif option == "2":
                print("\n PRINT WITH VARIABLES ")
                print("Variables is like giving a name for information.")
                print("You can use print to show the value inside the variables.")
                print("\nExample:")

                name = "Joshua"
                age = 18
                kilog = 51.3

                print('name = "Joshua"')
                print("age = 18")
                print("kilog = 51.3")

                print("\nOutput:")
                print("My name is", name, "my weight is", kilog, "and I am", age)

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
                print("\n STRING ")
                print("String is use to store a text.")
                print("It can contain letters, words and sentences.")
                print("Always put quotation when making a string.")
                print("\nExample:")

                name = "Joshua"

                print('name = "Joshua"')
                print("result")
                print(name)

            elif option == "2":
                print("\n INTEGER ")
                print("Integer is use for whole numbers.")
                print("It don't have a decimal numbers.")
                print("\nExample:")

                age = 18

                print("age = 18")
                print("Output:")
                print(age)

            elif option == "3":
                print("\n FLOAT ")
                print("Float is use for numbers with decimal.")
                print("It can contain numbers like 10.5, 20.75 and etc.")
                print("\nExample:")

                price = 99.50

                print("price = 99.50")
                print("Output:")
                print(price)

            elif option == "4":
                print("\n BOOLEAN ")
                print("Boolean only have two values which is True or False.")
                print("It is use for checking conditions and making decisions.")
                print("\nExample:")

                is_student = True

                print("is_student = True")
                print("Output:")
                print(is_student)

            elif option == "5":
                break

            else:
                print("Invalid choice!")

    elif choice == "3":
        print("Thank you for using this program!")
        break

    else:
        print("Choice not found try again.")
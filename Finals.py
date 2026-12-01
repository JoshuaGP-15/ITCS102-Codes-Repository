while True:
    print("\n MAIN MENu")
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
                name = "Joshua"
                age = 18 
                kilog = 51.3
                print("My name is", name,"my weigh is",kilog,"and i am",age)
                
                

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

    elif choice == "Anong kasunod na lesson pagtapos ng variables?hahaha":
           break 
        
        

    else:
        print("Choice not found try again.")

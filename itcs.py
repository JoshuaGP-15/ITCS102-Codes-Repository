
while True:
    print("\n MAIN MENU")
    print("choices:")
    print("1. Print")
    print("2. Variables")
    print("3. Input")
    print("4. Arithmetic Operators")
    print("5. Logical Operators")
    print("6. Lists")
    print("7. Exit")

    choice = input("Enter your choice > ")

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

                print("\n Try ")
                message = input("Enter a message ---> ")
                print("Output:")
                print(message)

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

                print("\n TRY IT YOURSELF ")
                name = input("Enter your name ---> ")
                age = int(input("Enter your age ---> "))
                kilog = float(input("Enter your weight ---> "))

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
                print("Output:")
                print(name)

                print("\n TRY IT YOURSELF ")
                name = input("Enter your name ---> ")
                print("Output:")
                print(name)

            elif option == "2":
                print("\n INTEGER ")
                print("Integer is use for whole numbers.")
                print("It don't have decimal numbers.")
                print("\nExample:")

                age = 18

                print("age = 18")
                print("Output:")
                print(age)

                print("\n TRY  ")
                age = int(input("Enter a whole number ---> "))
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

                print("\n TRY  ")
                price = float(input("Enter a decimal number ---> "))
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

                print("\n TRY  ")
                answer = input("Are you a student? (True/False) ---> ")
                is_student = answer == "True"
                print("Output:")
                print(is_student)

            elif option == "5":
                break

            else:
                print("Invalid choice!")

    elif choice == "3":
        while True:
            print("\n INPUT MENU ")
            print("Inputs lets you decide what to put.")
            print("1. Input String")
            print("2. Input Integer")
            print("3. Input Float")
            print("4. Input Boolean")
            print("5. Back to Main Menu")

            option = input("Choose an input type --> ")

            if option == "1":
                print("\n INPUT STRING ")
                print("String input is use to get text from the user.")
                print("You can use input() to ask the user.")
                print("\nExample:")

                print('name = input("Enter your name --> ")')

                name = input("Enter your name ---> ")

                print("\nOutput:")
                print("Hello", name)

                print("\n TRY  ")
                message = input("Enter another message ---> ")
                print("Your message is", message)

            elif option == "2":
                print("\n INPUT INTEGER ")
                print("Integer input is use to get whole numbers.")
                print("Use int() to convert the input into an integer.")
                print("\nExample:")

                print('age = int(input("Enter your age: "))')

                age = int(input("Enter your age ---> "))

                print("\nOutput:")
                print("Your age is", age)

                print("\n TRY  ")
                number = int(input("Enter another whole number ---> "))
                print("Your number is", number)

            elif option == "3":
                print("\n INPUT FLOAT ")
                print("Float input is use to get numbers with decimal.")
                print("Use float() to convert the input into a float.")
                print("\nExample:")

                print('price = float(input("Enter the price: "))')

                price = float(input("Enter the price-> "))

                print("\nOutput:")
                print("The price is", price)

                print("\n TRY ")
                number = float(input("Enter another decimal number ---> "))
                print("Your number is", number)

            elif option == "4":
                print("\n INPUT BOOLEAN ")
                print("Boolean input is use to get True or False.")
                print("Use True or False directly.")
                print("\nExample:")

                print('answer = input("Enter True or False ---> ")')
                print('answer = answer == "True"')

                answer = input("Enter True or False ---> ")
                answer = answer == "True"

                print("\nOutput:")
                print("Your answer is", answer)

                print("\n TRY ")
                answer = input("Enter True or False ---> ")
                answer = answer == "True"
                print("Your answer is", answer)

            elif option == "5":
                break

            else:
                print("Invalid choice!")

    elif choice == "4":
        while True:
            print("\n ARITHMETIC OPERATORS ")
            print("1. Addition (+)")
            print("2. Subtraction (-)")
            print("3. Multiplication (*)")
            print("4. Division (/)")
            print("5. Modulus (%)")
            print("6. Exponentiation (**)")
            print("7. Floor Division (//)")
            print("8. Back to Main Menu")

            option = input("Choose an operator ---> ")

            if option == "1":
                print("\n ADDITION ")
                print("Addition is use to add two numbers.")
                print("\nExample:")
                print("answer = 10 + 5")

                answer = 10 + 5

                print("\nOutput:")
                print(answer)

                print("\n TRy ")
                num1 = float(input("Enter first number ---> "))
                num2 = float(input("Enter second number ---> "))
                print("Answer:", num1 + num2)

            elif option == "2":
                print("\n SUBTRACTION ")
                print("Subtraction is use to subtract two numbers.")
                print("\nExample:")
                print("answer = 10 - 5")

                answer = 10 - 5

                print("\nOutput:")
                print(answer)

                print("\n TRY  ")
                num1 = float(input("Enter first number ---> "))
                num2 = float(input("Enter second number ---> "))
                print("Answer:", num1 - num2)

            elif option == "3":
                print("\n MULTIPLICATION ")
                print("Multiplication is use to multiply two numbers.")
                print("\nExample:")
                print("answer = 10 * 5")

                answer = 10 * 5

                print("\nOutput:")
                print(answer)

                print("\n TRY ")
                num1 = float(input("Enter first number ---> "))
                num2 = float(input("Enter second number ---> "))
                print("Answer:", num1 * num2)

            elif option == "4":
                print("\n DIVISION ")
                print("Division is use to divide two numbers.")
                print("\nExample:")
                print("answer = 10 / 5")

                answer = 10 / 5

                print("\nOutput:")
                print(answer)

                print("\n TRY  ")
                num1 = float(input("Enter first number ---> "))
                num2 = float(input("Enter second number ---> "))
                if num2 != 0:
                    print("Answer:", num1 / num2)
                else:
                    print("Cannot divide by zero!")

            elif option == "5":
                print("\n MODULUS ")
                print("Modulus is use to get the remainder.")
                print("\nExample:")
                print("answer = 10 % 3")

                answer = 10 % 3

                print("\nOutput:")
                print(answer)

                print("\n TRY  ")
                num1 = int(input("Enter first number ---> "))
                num2 = int(input("Enter second number ---> "))
                if num2 != 0:
                    print("Answer:", num1 % num2)
                else:
                    print("Cannot divide by zero!")

            elif option == "6":
                print("\n EXPONENTIATION ")
                print("Exponentiation is use to raise a number to a power.")
                print("\nExample:")
                print("answer = 2 ** 3")

                answer = 2 ** 3

                print("\nOutput:")
                print(answer)

                print("\n TRY  ")
                num1 = float(input("Enter base number ---> "))
                num2 = float(input("Enter exponent ---> "))
                print("Answer:", num1 ** num2)

            elif option == "7":
                print("\n FLOOR DIVISION ")
                print("Floor division is use to divide and round down.")
                print("\nExample:")
                print("answer = 10 // 3")

                answer = 10 // 3

                print("\nOutput:")
                print(answer)

                print("\n TRY  ")
                num1 = float(input("Enter first number ---> "))
                num2 = float(input("Enter second number ---> "))
                if num2 != 0:
                    print("Answer:", num1 // num2)
                else:
                    print("Cannot divide by zero!")

            elif option == "8":
                break

            else:
                print("Invalid chce")

    elif choice == "5":
        while True:
            print("\n LOGICAL OPERATORS ")
            print("1. and")
            print("2. or")
            print("3. not")
            print("4. Back to Main Menu")

            option = input("Choose a logical operator --> ")

            if option == "1":
                print("\n and OPERATOR ")
                print("and is use when both conditions are True.")
                print("\nExample:")
                print("answer = 10 > 5 and 5 > 2")

                answer = 10 > 5 and 5 > 2

                print("\nOutput:")
                print(answer)

                print("\n TRY ")
                num1 = int(input("Enter first number ---> "))
                num2 = int(input("Enter second number ---> "))
                answer = num1 > 5 and num2 > 2
                print("Answer:", answer)

            elif option == "2":
                print("\n or OPERATOR ")
                print("or is use when at least one condition is True.")
                print("\nExample:")
                print("answer = 10 < 5 or 5 > 2")

                answer = 10 < 5 or 5 > 2

                print("\nOutput:")
                print(answer)

                print("\n TRY  ")
                num1 = int(input("Enter first number ---> "))
                num2 = int(input("Enter second number ---> "))
                answer = num1 < 5 or num2 > 2
                print("Answer:", answer)

            elif option == "3":
                print("\n not OPERATOR ")
                print("not is use to reverse the result.")
                print("\nExample:")
                print("answer = not (10 > 5)")

                answer = not (10 > 5)

                print("\nOutput:")
                print(answer)

                print("\n TRY")
                num = int(input("Enter a number ---> "))
                answer = not (num > 5)
                print("Answer:", answer)

            elif option == "4":
                break

            else:
                print("Invalid choice!")

    elif choice == "6":
        while True:
            print("\n LIST MENU ")
            print("1. Append")
            print("2. Insert")
            print("3. Remove")
            print("4. Pop")
            print("5. Len")
            print("6. Back to Main Menu")

            option = input("Choose a list operator ---> ")

            if option == "1":
                print("\n APPEND ")
                print("Append is use to add an item at the end of a list.")
                print("\nExample:")

                fruits = ["orange", "banana", "apple", "rambutan"]
                jeep = ["joshua", "bobet", "kerwin", "spiderman"]

                print('fruits.append("mango")')
                print('jeep.append("ironman")')

                fruits.append("mango")
                jeep.append("ironman")

                print("\nOutput:")
                print(fruits)
                print(jeep)

                print("\n TRY ")
                item = input("Enter a fruit to add ---> ")
                fruits.append(item)
                tao = input("add passenger --->")
                jeep.append(tao)
                print("Output:")
                print(fruits)
                print(jeep)

            elif option == "2":
                print("\n INSERT ")
                print("Insert is use to add an item at a specific position.")
                print("\nExample:")

                fruits = ["orange", "banana", "apple", "rambutan"]
                jeep = ["joshua", "bobet", "kerwin", "spiderman"]

                print('fruits.insert(1, "mango")')
                print('jeep.insert(1, "ironman")')

                fruits.insert(1, "mango")
                jeep.insert(1, "ironman")

                print("\nOutput:")
                print(fruits)
                print(jeep)

                print("\n TRY ")
                item = input("Enter a fruit to insert ---> ")
                fruits.insert(1, item)
                print("Output:")
                print(fruits)

            elif option == "3":
                print("\n REMOVE ")
                print("Remove is use to remove a specific item in a list.")
                print("\nExample:")

                fruits = ["orange", "banana", "apple", "rambutan"]
                jeep = ["joshua", "bobet", "kerwin", "spiderman"]

                print('fruits.remove("banana")')
                print('jeep.remove("bobet")')

                fruits.remove("banana")
                jeep.remove("bobet")

                print("\nOutput:")
                print(fruits)
                print(jeep)

                print("\n TRY ")
                item = input("Enter a fruit to remove ---> ")
                if item in fruits:
                    fruits.remove(item)
                    print("Output:")
                    print(fruits)
                else:
                    print("Item not found!")

            elif option == "4":
                print("\n POP ")
                print("Pop is use to remove the last item in a list.")
                print("\nExample:")

                fruits = ["orange", "banana", "apple", "rambutan"]
                jeep = ["joshua", "bobet", "kerwin", "spiderman"]

                print("fruits.pop()")
                print("jeep.pop()")

                fruits.pop()
                jeep.pop()

                print("\nOutput:")
                print(fruits)
                print(jeep)

                print("\n TRY ")
                fruits = ["orange", "banana", "apple", "rambutan"]
                fruits.pop()
                print("Output:")
                print(fruits)

            elif option == "5":
                print("\n LEN ")
                print("Len is use to count the number of items in a list.")
                print("\nExample:")

                fruits = ["orange", "banana", "apple", "rambutan"]
                jeep = ["joshua", "bobet", "kerwin", "spiderman"]

                print("len(fruits)")
                print("len(jeep)")

                print("\nOutput:")
                print(len(fruits))
                print(len(jeep))

                print("\n TRY ")
                item = input("Enter a fruit ---> ")
                fruits.append(item)
                print("Number of fruits:", len(fruits))

            elif option == "6":
                break

            else:
                print("Invalid choice!")

    elif choice == "7":
        print("Thank you for using my program!")
        break

    else:
        print("Choice not found try again.")

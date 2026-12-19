
#Joshua G Pauyo 
#finalprojectexam


while True:
    print("\n MAIN MENU")
    print("choices:")
    print("1. Print")
    print("2. Variables")
    print("3. Input")
    print("4. Arithmetic Operators")
    print("5. logical operators")
    print("6. Lists")
    print("7. Conditional Statements")
    print("8. Loops")
    print("9. Exit")

    choice = input("Enter your choice > ")

    if choice == "1":
        while True:
            print("\n PRINT MENU ")
            print("1. Simple Print")
            print("2. Print with Variables")
            print("3. Try mo!")
            print("4. Back to Main Menu")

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
                print('print("My name is",name,"my weight is",kilog,"and I am",age)')

                name = "Joshua"
                age = 18
                kilog = 51.3

                print('name = "Joshua"')
                print("age = 18")
                print("kilog = 51.3")

                print("\nOutput:")
                print("My name is", name, "my weight is", kilog, "and I am", age)

            elif option == "3":
                print("\n Try mo! ")
                print('Write a code that prints "Hello World".')
                answer = input("Enter your code ---> ")

                if answer == 'print("Hello World")':
                    print("\nCorrect!")
                    print("Output:")
                    print("Hello World")
                else:
                    print("Incorrect! The correct code is:")
                    print('print("Hello World")')

            elif option == "4":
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
            print("5. Try mo!")
            print("6. Back to Main Menu")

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

            elif option == "2":
                print("\n INTEGER ")
                print("Integer is use for whole numbers.")
                print("It don't have decimal numbers.")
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
                print("\n Try mo! ")
                print('Create a string variable named name with the value "Joshua".')
                answer = input("Enter your code ---> ")

                if answer == 'name = "Joshua"':
                    print("Correct!")
                    print("Output:")
                    print("Joshua")
                else:
                    print('Incorrect! The correct code is name = "Joshua"')

            elif option == "6":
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
            print("5. Try mo!")
            print("6. Back to Main Menu")

            option = input("Choose an input type --> ")

            if option == "1":
                print("\n INPUT STRING ")
                print("String input is use to get text from the user.")
                print("You can use input() to ask the user.")
                print("\nExample:")
                print('name = input("Enter your name --> ")')
                print("\nOutput:")
                print("Enter your name --> Joshua")
                print("Hello Joshua")

            elif option == "2":
                print("\n INPUT INTEGER ")
                print("Integer input is use to get whole numbers.")
                print("Use int() to convert the input into an integer.")
                print("\nExample:")
                print('age = int(input("Enter your age: "))')
                print("\nOutput:")
                print("Enter your age: 18")
                print("Your age is 18")

            elif option == "3":
                print("\n INPUT FLOAT ")
                print("Float input is use to get numbers with decimal.")
                print("Use float() to convert the input into a float.")
                print("\nExample:")
                print('price = float(input("Enter the price: "))')
                print("\nOutput:")
                print("Enter the price: 99.50")
                print("The price is 99.5")

            elif option == "4":
                print("\n INPUT BOOLEAN ")
                print("Boolean input is use to get True or False.")
                print("Use True or False directly.")
                print("\nExample:")
                print('answer = input("Enter True or False ---> ")')
                print('answer = answer == "True"')
                print("\nOutput:")
                print("Enter True or False ---> True")
                print("Your answer is True")

            elif option == "5":
                print("\n Try mo! ")
                print("Create an input that asks the user for their name.")
                answer = input("Enter your code ---> ")

                if answer == 'name = input("Enter your name --> ")':
                    print("Correct!")
                    print("Your code will ask the user to enter their name.")
                else:
                    print("Incorrect!")
                    print('Hint: name = input("Enter your name --> ")')

            elif option == "6":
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
            print("8. Try mo!")
            print("9. Back to Main Menu")

            option = input("Choose an operator ---> ")

            if option == "1":
                print("\n ADDITION ")
                print("Addition is use to add two numbers.")
                print("\nExample:")
                print("a = 10")
                print("b = 3")
                print("print(a + b)")

                a = 10
                b = 3

                print("\nOutput:")
                print(a + b)

            elif option == "2":
                print("\n SUBTRACTION ")
                print("Subtraction is use to subtract two numbers.")
                print("\nExample:")
                print("a = 10")
                print("b = 3")
                print("print(a - b)")

                a = 10
                b = 3

                print("\nOutput:")
                print(a - b)

            elif option == "3":
                print("\n MULTIPLICATION ")
                print("Multiplication is use to multiply two numbers.")
                print("\nExample:")
                print("a = 10")
                print("b = 3")
                print("print(a * b)")

                a = 10
                b = 3

                print("\nOutput:")
                print(a * b)

            elif option == "4":
                print("\n DIVISION ")
                print("Division is use to divide two numbers.")
                print("\nExample:")
                print("a = 10")
                print("b = 3")
                print("print(a / b)")

                a = 10
                b = 3

                print("\nOutput:")
                print(a / b)

            elif option == "5":
                print("\n MODULUS ")
                print("Modulus is use to get the remainder.")
                print("\nExample:")
                print("a = 10")
                print("b = 3")
                print("print(a % b)")

                a = 10
                b = 3

                print("\nOutput:")
                print(a % b)

            elif option == "6":
                print("\n EXPONENTIATION ")
                print("Exponentiation is use to raise a number to a power.")
                print("\nExample:")
                print("a = 10")
                print("b = 3")
                print("print(a ** b)")

                a = 10
                b = 3

                print("\nOutput:")
                print(a ** b)

            elif option == "7":
                print("\n FLOOR DIVISION ")
                print("Floor division is use to divide and round down.")
                print("\nExample:")
                print("a = 10")
                print("b = 3")
                print("print(a // b)")

                a = 10
                b = 3

                print("\nOutput:")
                print(a // b)

            elif option == "8":
                print("\n Try mo! ")
                print("Write a code that adds 15 and 5.")
                answer = input("Enter your code ---> ")

                if answer == "print(15 + 5)":
                    print("Correct!")
                    print("Output:")
                    print(15 + 5)
                else:
                    print("Incorrect!")
                    print("Hint: print(15 + 5)")

            elif option == "9":
                break

            else:
                print("Invalid choice!")

    elif choice == "5":
        while True:
            print("\n logical operators ")
            print("1. and")
            print("2. or")
            print("3. not")
            print("4. Back to Main Menu")

            option = input("Choose a logical operator --> ")

            if option == "1":
                print("\n and OPERATOR ")
                print("and is use when both conditions are True.")
                print("\nExample:")
                print("example = 10 > 5 and 5 > 2")

                answer = 10 > 5 and 5 > 2

                print("\nOutput:")
                print(answer)

            elif option == "2":
                print("\n or OPERATOR ")
                print("or is use when at least one condition is True.")
                print("\nExample:")
                print("example = 10 < 5 or 5 > 2")

                answer = 10 < 5 or 5 > 2

                print("\nOutput:")
                print(answer)

            elif option == "3":
                print("\n not OPERATOR ")
                print("not is use to reverse the result.")
                print("\nExample:")
                print("answer = not (10 > 5)")

                answer = not (10 > 5)

                print("\nOutput:")
                print(answer)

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
            print("6. Try mo!")
            print("7. Back to Main Menu")

            option = input("Choose a list operator ---> ")

            if option == "1":
                fruits = ["orange", "banana", "apple", "rambutan"]
                jeep = ["joshua", "bobet", "kerwin", "spiderman"]

                print("\n APPEND ")
                print("Append is use to add an item at the end of a list.")
                print("\nExample:")
                print('fruits.append("mango")')
                print('jeep.append("ironman")')

                fruits.append("mango")
                jeep.append("ironman")

                print("\nOutput:")
                print(fruits)
                print(jeep)

            elif option == "2":
                fruits = ["orange", "banana", "apple", "rambutan"]
                jeep = ["joshua", "bobet", "kerwin", "spiderman"]

                print("\n INSERT ")
                print("Insert is use to add an item at a specific position.")
                print("\nExample:")
                print('fruits.insert(1, "mango")')
                print('jeep.insert(1, "ironman")')

                fruits.insert(1, "mango")
                jeep.insert(1, "ironman")

                print("\nOutput:")
                print(fruits)
                print(jeep)

            elif option == "3":
                fruits = ["orange", "banana", "apple", "rambutan"]
                jeep = ["joshua", "bobet", "kerwin", "spiderman"]

                print("\n REMOVE ")
                print("Remove is use to remove a specific item in a list.")
                print("\nExample:")
                print('fruits.remove("banana")')
                print('jeep.remove("bobet")')

                fruits.remove("banana")
                jeep.remove("bobet")

                print("\nOutput:")
                print(fruits)
                print(jeep)

            elif option == "4":
                fruits = ["orange", "banana", "apple", "rambutan"]
                jeep = ["joshua", "bobet", "kerwin", "spiderman"]

                print("\n POP ")
                print("Pop is use to remove the last item in a list.")
                print("\nExample:")
                print("fruits.pop()")
                print("jeep.pop()")

                fruits.pop()
                jeep.pop()

                print("\nOutput:")
                print(fruits)
                print(jeep)

            elif option == "5":
                fruits = ["orange", "banana", "apple", "rambutan"]
                jeep = ["joshua", "bobet", "kerwin", "spiderman"]

                print("\n LEN ")
                print("Len is use to count the number of items in a list.")
                print("\nExample:")
                print('fruits = ["orange", "banana", "apple", "rambutan"]')
                print('jeep = ["joshua", "bobet", "kerwin", "spiderman"]')
                print("len(fruits)")
                print("len(jeep)")

                print("\nOutput:")
                print(len(fruits))
                print(len(jeep))

            elif option == "6":
                print("\n Try mo! ")
                print("Write a code that adds mango to the fruits list.")
                answer = input("Enter your code ---> ")

                if answer == 'fruits.append("mango")':
                    fruits = ["orange", "banana", "apple", "rambutan"]
                    fruits.append("mango")
                    print("Correct!")
                    print("Output:")
                    print(fruits)
                else:
                    print("Incorrect!")
                    print('Hint: fruits.append("mango")')

            elif option == "7":
                break

            else:
                print("Invalid choice!")

    elif choice == "7":
        while True:
            print("\n CONDITIONAL STATEMENTS ")
            print("1. If Statement")
            print("2. If-Elif-Else Statement")
            print("3. Nested If Statement")
            print("4. Try mo!")
            print("5. Back to Main Menu")

            option = input("Choose a conditional statement ---> ")

            if option == "1":
                print("\n IF STATEMENT ")
                print("If statement is use to check if a condition is True.")
                print("If the condition is True, the code inside it will run.")
                print("\nExample from Shipping Receipt:")

                print("""
if free_shipping:
    print('You got Free-shipping!!')
    total_cost = 0.00
""")

                print("Explanation:")
                print("This checks if the item qualifies for free shipping.")
                print("If the condition is True, the shipping cost becomes 0.")

            elif option == "2":
                print("\n IF-ELIF-ELSE STATEMENT ")
                print("If-elif-else is use to check multiple conditions.")
                print("It checks each condition until one is True.")
                print("\nExample from Shipping Receipt:")

                print("""
if free_shipping:
    print('You got Free-shipping!!')
    total_cost = 0.00

elif is_international == True and is_express == True:
    print('International Express')
    total_cost = (base_cost * 1.40) + 50

elif is_express == True or (is_international == True and weight > 20):
    print('Express or Heavy International')
    total_cost = (base_cost * 1.20) + 25

elif weight > 30 or distance > 1000:
    print('Oversized!')
    total_cost = base_cost + 30

else:
    total_cost = base_cost
""")

                print("Explanation:")
                print("The program checks the shipping conditions.")
                print("It calculates the shipping cost depending on the conditions.")
                print("If none of the conditions are True, else will run.")

            elif option == "3":
                print("\n NESTED IF STATEMENT ")
                print("Nested if is an if statement inside another if statement.")
                print("It checks another condition inside the first condition.")
                print("\nExample from Shipping Receipt:")

                print("""
if is_international == True:
    if is_express == True:
        print('International Express')
        total_cost = (base_cost * 1.40)
    else:
        print('International Standard')
else:
    print('Local Shipping')
""")

                print("Explanation:")
                print("The first if checks if the shipping is international.")
                print("The second if checks if it is also express.")
                print("The second condition will only be checked if the first is True.")

            elif option == "4":
                print("\n Try mo! ")
                print("Write an if statement that checks if 10 is greater than 5.")
                answer = input("Enter your code ---> ")

                if answer == "if 10 > 5:":
                    print("Correct!")
                    print("The condition is True.")
                    print("The code inside the if statement will run.")
                else:
                    print("Incorrect!")
                    print("Hint: if 10 > 5:")

            elif option == "5":
                break

            else:
                print("Invalid choice!")

    elif choice == "8":
        while True:
            print("\n LOOPS MENU ")
            print("1. For Loop")
            print("2. While Loop")
            print("3. Try mo!")
            print("4. Back to Main Menu")

            option = input("Choose a loop type ---> ")

            if option == "1":
                print("\n FOR LOOP ")
                print("A for loop repeats a code a specific number of times or goes through each item in a sequence.")
                print("for starts the loop.")
                print("i is the loop variable.")
                print("range(5) repeats the code 5 times.")
                print("print() displays Hello World.")

                print("\nExample:")
                print("""
for i in range(5):
    print("Hello World")
""")

                print("Explanation:")
                print("The for loop repeats the code 5 times.")
                print("The variable i represents each repetition.")
                print("The loop automatically stops after 5 repetitions.")

            elif option == "2":
                print("\n WHILE LOOP ")
                print("A while loop repeats a code as long as the condition is True.")
                print("number = 1 sets the starting value.")
                print("while number <= 5 checks if the condition is True.")
                print("print(number) displays the number.")
                print("number += 1 increases the number by 1.")
                print("The loop stops when the condition becomes False.")

                print("\nExample:")
                print("""
number = 1

while number <= 5:
    print(number)
    number += 1
""")

                print("Explanation:")
                print("The while loop starts with number = 1.")
                print("It checks if the number is less than or equal to 5.")
                print("It displays the number and increases it by 1.")
                print("The loop stops when the number becomes greater than 5.")

            elif option == "3":
                print("\n Try mo! ")
                print("Write a for loop that repeats Hello World 5 times.")
                answer = input("Enter your code ---> ")

                if answer == "for i in range(5):":
                    print("Correct!")
                    print("You have written the first line of a for loop.")
                    print("The loop needs an indented print statement:")
                    print('    print("Hello World")')
                else:
                    print("Incorrect!")
                    print("Hint: for i in range(5):")

            elif option == "4":
                break

            else:
                print("Invalid choice!")

    elif choice == "9":
        print("Thank you for using my program!")
        break

    else:
        print("Choice not found try again.")
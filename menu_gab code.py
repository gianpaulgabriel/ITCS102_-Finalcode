#=================== PYTHON LESSON MENU ===================

student_name = input("Enter your name: ")
student_section = input("Enter your section: ")
wants_lesson = input("Would you like to start learning? (YES/NO): ").strip().upper()

display_name = student_name.title()
display_section = student_section.title()
print(f"\nStudent: {display_name}\nSection: {display_section}\n")

if wants_lesson == "NO":
    print("No problem, see you next time!")
elif wants_lesson != "YES":
    print("Please type YES or NO only. Thank you!")

while wants_lesson == "YES":
    print("\n=============== MAIN MENU ===============")
    print("1. Printing in Python")
    print("2. Variables in Python")
    print("3. Conditional Statements")
    print("4. Looping Statements")
    print("5. Lists")
    print("6. Dictionaries")
    print("7. Functions")
    print("8. Exit\n")
    main_choice = input("Pick a topic: ")

    #========================================
    # 1. PRINTING
    #========================================
    if main_choice == "1":
        while True:
            print("\n=============== PRINTING ===============")
            print("1. definition")
            print("2. Basic printing")
            print("3. Strings and concatenation")
            print("4. Back to main menu\n")
            pick = input("Enter a number: ")

            if pick == "1":
                print("-------------------DEFINITION-------------------")
                print("\nprinting function is used to display your text ")
                print("----------------------------------------")
            elif pick == "2":
                print("\n------------ Basic Printing ------------")
                print("Code:")
                print('print("van")\nprint("rollsroyce")\nprint("gian")')
                print("\nOutput:\nvan\nrollsroyce\ngian")
                print("----------------------------------------")

            elif pick == "3":
                print("\n------- Strings and Concatenation -------")
                print("Variable\tValue")
                print('first  \t=\t"avengers"\nsecond \t=\t"dooms"\nthird  \t=\t"day"')
                print('\nCode:\nprint(first + " " + second + " " + third)')
                print("\nOutput:\navengers dooms day")
                print("\nPrinting a new line:")
                print('print("Line one\\nLine two")')
                print("\nOutput:\nLine one\nLine two")
                print("----------------------------------------")

            elif pick == "4":
                break
            else:
                print("Invalid choice, try again.")

    #---------------------------------------------------------
    # 2. VARIABLES
    #---------------------------------------------------------
    elif main_choice == "2":
        while True:
            print("\n=============== VARIABLES ===============")
            print("1. Definition")
            print("2. Computing with variables (sample run)")
            print("3. Explanation of the code")
            print("4. Back to main menu\n")
            pick = input("Enter a number: ")

            if pick == "1":
                print("----------------DEFINITION---------------")
                print("\nA variable is a named storage used to hold data or information in a program.")

            elif pick == "2":
                print("\n----------------------------------------")
                print("Enter the price: 50")
                print("Enter the quantity: 3")
                print("Total price: 150")
                print("----------------------------------------")

            elif pick == "3":
                print("\n----------------------------------------")
                print('price = int(input("Enter the price: "))')
                print('quantity = int(input("Enter the quantity: "))')
                print("total = price * quantity")
                print('print("Total price:", total)')
                print("\nprice stores the item's price,")
                print("quantity stores the number of items,")
                print("total stores the calculated amount,")
                print("and print displays the result.")
                print("----------------------------------------")

            elif pick == "4":
                break
            else:
                print("Invalid choice, try again.")

    #---------------------------------------------------------
    # 3. CONDITIONAL STATEMENTS
    #---------------------------------------------------------
    elif main_choice == "3":
        while True:
            print("\n========== CONDITIONAL STATEMENTS ==========")
            print("1. Definition")
            print("2. Sample program")
            print("3. Back to main menu\n")
            pick = input("Enter a number: ")

            if pick == "1":
              print("\nA conditional statement is used to")
              print("make decisions in a program.")
              print("It checks whether a condition is met")
              print("before executing a specific instruction.")
              print("It helps a program decide which action")
              print("to perform based on a given condition.")

            elif pick == "2":
              print("\n----------------------------------------")
              print("EXAMPLE: AGE CHECKER\n")
              print('age = int(input("Enter your age: "))\n')
              print("if age >= 18:")
              print('    print("You are an adult")')
              print("elif age >= 0:")
              print('    print("You are a minor")')
              print("else:")
              print('    print("Invalid age")')
              print("\nOUTPUT:")
              print("age = 20  ->  You are an adult")
              print("age = 15  ->  You are a minor")
              print("age = 10  ->  You are a minor")
              print("age = -5  ->  Invalid age")
              print("----------------------------------------")

            elif pick == "3":
                break
            else:
                print("Invalid choice, try again.")

    #---------------------------------------------------------
    # 4. LOOPING STATEMENTS
    #---------------------------------------------------------
    elif main_choice == "4":
        while True:
            print("\n============ LOOPING STATEMENTS ============")
            print("1. Definition")
            print("2. For loop sample (try it!)")
            print("3. While loop sample")
            print("4. Back to main menu\n")
            pick = input("Enter a number: ")

            if pick == "1":
                print("\nA loop is a programming structure that")
                print("allows a set of instructions to run")
                print("repeatedly without writing the same code")
                print("over and over again.")

            elif pick == "2":
                print("\n----------------------------------------")
                print("FOR LOOP: COUNTDOWN\n")
                print('start = int(input("Enter a starting number: "))')
                print("for number in range(start, 0, -1):")
                print('    print(number)')
                print('print("Countdown finished!")')
                print("\nNow you try it!")
                try:
                    start = int(input("Enter a starting number: "))
                    if start > 0:
                        for number in range(start, 0, -1):
                            print(number)
                        print("Countdown finished!")
                    else:
                        print("Please enter a number greater than zero.")
                except ValueError:
                    print("That is not a whole number.")
                print("----------------------------------------")
            elif pick == "3":
                print("\n----------------------------------------")
                print("WHILE LOOP: NUMBER COUNTER\n")
                print("count = 1")
                print("while count <= 5:")
                print("    print(count)")
                print("    count += 1")
                print("\nOUTPUT:")
                print("1\n2\n3\n4\n5")
                print("----------------------------------------")
            elif pick == "4":
                break
            else:
                print("Invalid choice, try again.")

    #---------------------------------------------------------
    # 5. LISTS (ARRAYS)
    #---------------------------------------------------------
    elif main_choice == "5":
        while True:
            print("\n================ LISTS ================")
            print("1. Definition")
            print("2. Sample program")
            print("3. Back to main menu\n")
            pick = input("Enter a number: ")

            if pick == "1":
              print("\nA list is a collection of multiple values")
              print("stored in a single variable.")
              print("Each value has its own position called")
              print("an index, starting from 0.")

            elif pick == "2":
                print("\n----------------------------------------")
                print("LIST SAMPLE PROGRAM\n")
                print("#              0          1          2")
                print('students = ["John", "Mark", "Anna"]')
                print('students.append("James")')
                print("print(students[2])")
                print("print(students)")
                print("\nOUTPUT:")
                print("Anna")
                print("['John', 'Mark', 'Anna', 'James']")
                print("----------------------------------------")

            elif pick == "3":
                break
            else:
                print("Invalid choice, try again.")

    #---------------------------------------------------------
    # 6. DICTIONARIES
    #---------------------------------------------------------
    elif main_choice == "6":
        while True:
            print("\n============== DICTIONARIES ==============")
            print("1. Definition")
            print("2. Sample program")
            print("3. Back to main menu\n")
            pick = input("Enter a number: ")

            if pick == "1":
              print("\nA dictionary stores information using")
              print("key:value pairs inside curly braces { }.")
              print("Each key has a corresponding value,")
              print("which can be accessed using its key.")

            elif pick == "2":
                print("\n----------------------------------------")
                print("DICTIONARY SAMPLE PROGRAM\n")
                print("person = {")
                print('    "name": "Gian",')
                print('    "age": 18,')
                print('    "course": "BSIT"')
                print("}")
                print('person["age"] = 18')
                print('print(person["name"])')
                print('print(person["age"])')
                print('print(person["course"])')
                print("\nOUTPUT:")
                print("Gian\n18\nBSIT")
                print("----------------------------------------")
            elif pick == "3":
                break
            else:
                print("Invalid choice, try again.")

    #---------------------------------------------------------
    # 7. FUNCTIONS
    #---------------------------------------------------------
    elif main_choice == "7":
        while True:
            print("1. Definition")
            print("2. Common list functions")
            print("3. Functions that return a value")
            print("4. Back to main menu\n")
            pick = input("Enter a number: ")
         
            if pick == "1":
                print("\n================ FUNCTIONS ================")
                print("DEFINITION:")
                print("A function is a reusable block of code that")
                print("does one job and runs only when it is called.\n")
          
            elif pick == "2":
                print("\n----------------------------------------")
                print("append() ---> add an item at the end")
                print("insert() ---> add an item at a chosen position")
                print("remove() ---> delete an item by its value")
                print("pop()    ---> delete an item by its position")
                print("----------------------------------------")

            elif pick == "3":
                print("\n----------------------------------------")
                print("Example #1\n")
                print("def add_numbers(a, b):")
                print("    return a + b")
                print("result = add_numbers(10, 5)")
                print("print(result)")
                print("\nOUTPUT:\n15")
            
                print("\n----------------------------------------")
                print("Example #2\n")
                print("def favorite_game(name):")
                print('    return f"My favorite game is {name}"')
                print('print(favorite_game("Mobile Legends"))')
                print("\nOUTPUT:\nMy favorite game is Mobile Legends")
                print("----------------------------------------")
            elif pick == "4":
                break
            else:
                print("Invalid choice, try again.")

    #---------------------------------------------------------
    # 8. EXIT
    #---------------------------------------------------------
    elif main_choice == "8":
        print("Okay, bye nigg!")
        break

    else:
        print("Invalid choice, please pick 1 to 8.")

else:
    print("arigato san!")

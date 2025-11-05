try:
    a = float(input("Enter a first number : "))

    b = float(input("Enter a second number : "))

    print("Press + for addition \nPress - for subtraction \nPress * for multiplication \nPress / for division ")

    o = input("Enter the operation you want to perform : ")

    match o:
        case "+" :
            print(f"The output is {a+b}")
        
        case "-" :
            print(f"The output is {a-b}")

        case "*" :
            print(f"The output is {a*b}")

        case "/" :
            if b != 0:
                print(f"The output is {a/b}")
            else:
                print("Cannot be divided by 0")
        
        case _:
            print("Error occured!")

except ValueError:
    print("Enter a numeric value of a and b")

except Exception as e:
    print("Error! : {e}")
    


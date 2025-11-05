import math

try:
    a = float(input("Enter a number :"))

    print("Press 1 for using sine function \nPress 2 for using square root \nPress 3 for using cube root \nPress 4 for using logarithm base 10 \nPress 5 for using exponential ")

    o = int(input("Enter a number between 1 to 5 to perform specific operations : "))

    match o:
        case 1 :
            print(f"The output is {math.sin(a)}")
        
        case 2 :
            if a<0:
                print("Invalid!")
            else:
                print(f"The output is {math.sqrt(a)}")

        case 3 :
            if a<0:
                print("Invalid!")
            else:
                print(f"The output is {math.cbrt(a)}")
        
        case 4 :
            if a<0:
                print("Please enter a positive value")
            elif a == 0:
                print("Cannot use 0")
            else:
                print(f"The output is {math.log10(a)}")

        case 5 :
            print(f"The output is {math.exp(a)}")

        case _ :
            print("Error occured!")

except ValueError:
    print("Enter a number for getting output")

except Exception as e:
    print(f"Error! {e}")






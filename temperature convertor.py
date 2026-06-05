while True:
 choice = input("Please enter your choice ('c' for Celsius and 'f' for Fahrenheit):").lower()
 if choice == "c":
    c = float(input("Enter the temperature in Celsius: "))
    f = ( c * 9 / 5) + 32
    print("The temperature to Fahrenheit is:", f)
 elif choice == "f":
    f = float(input("Enter the temperature in Fahrenheit:"))
    c = (f - 32) * 5 / 9
    print("The temperature to Celsius is:", c)
 else:
    print("Invalid choice")

 run_again = input("Would you like to continue? (yes/no): ").lower()
 if run_again != "yes":
        print("Thank you for using the converter!")
        break

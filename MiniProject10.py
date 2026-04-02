#Number Utility Tool

def convert_number(num):
    print("Binary     :", bin(num))
    print("Octal      :", oct(num))
    print("Hexadecimal:", hex(num))

def format_with_commas(num):
    print("Formatted with commas:", format(num, ","))

def scientific_notation(num):
    print("Scientific notation:", format(num, "e"))

def main():
    while True:
        print("\nNumber Utility Tool")
        print("1. Convert to Binary/Oct/Hex")
        print("2. Format Number with Commas")
        print("3. Scientific Notation")
        print("4. Exit")

        choice = int(input("Enter your choice: "))
        number = float(input("Enter a number: ")) if choice != 4 else None

        if choice == 1:
            convert_number(int(number))
        elif choice == 2:
            format_with_commas(number)
        elif choice == 3:
            scientific_notation(number)
        elif choice == 4:
            break
        else:
            print("Invalid choice")

main()
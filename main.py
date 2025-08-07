from inputs import get_inputs
from calculator import add_numbers

while True:
    num1, num2 = get_inputs()
    add_numbers(num1, num2)

    choice = input("Do you want to add more numbers? (yes/no): ").lower()
    if choice == 'no':
        print("Thank you for using the program. Goodbye!")
        break

import random

while True:
    choice=input("Roll the dice? (press (y/n): ").lower()
    if choice =='y':
        die1=random.randint(1,6)
        die2=random.randint(1,6)
        print(f'{die1} and {die2}')
    elif choice == 'n':
        print("Okay,thank you!")
        break
    else:
        print("Invalid input. please enter only 'y' or 'n'.")
        

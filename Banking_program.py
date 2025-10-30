def show_balance(balance):
    print(f'Your balace is {balance: .2f}')

def withdraw(balance):
    withdrawing = int(input('Please enter the amount to withdraw : '))
    if withdrawing > balance:
        print('Insuficient fund')
        return 0
    
    else:
        print('you have succesfully withdrawn')
        return withdrawing

def deposit():
    adding = int(input('Enter the amount you want to Deposit : '))
    if adding < 0:
        print('invalid number')
        return 0
    else:
        return adding

def main():
    is_runnig = True
    balance = 0

    while is_runnig:
    
        choice = input('Please select the number between 1/4 : ')

        if choice == '1':
            show_balance(balance)
            
        elif choice == '2':
            balance -= withdraw(balance)

        elif choice == '3':
                balance += deposit()

        elif choice == '4':
            is_runnig = False

        else:
            print('Invalid number')

    print('Thanks for comming')

if __name__== '__main__':   
    main()
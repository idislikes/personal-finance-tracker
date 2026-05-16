import json

expenses = []
balance = 0
history = []


def save_data():
    data = {
        'expenses': expenses,
        'balance': balance,
        'history': history
    }

    with open('finance.json', 'w') as file:
        json.dump(data, file)


def load_data():
    global expenses, balance, history

    try:
        with open('finance.json', 'r') as file:
            data = json.load(file)
            expenses = data['expenses']
            balance = data['balance']
            history = data['history']
    except FileNotFoundError:
        pass


load_data()

while True:
    print('1 add income')
    print('2 add expense')
    print('3 show expenses')
    print('4 total spent')
    print('5 show balance')
    print('6 history')
    print('7 exit')
    print('8 filter by category')

    choice = input('choose: ')

    if choice == '1':
        income = float(input('enter income: '))
        balance += income
        history.append(f'income {income}')

    elif choice == '2':
        category = input('enter category: ')
        amount = float(input('enter amount: '))

        if amount <= balance:
            expense = {
                'category': category,
                'amount': amount
            }

            expenses.append(expense)
            balance -= amount
            history.append(f'expense {category} {amount}')
        else:
            print('not enough money')

    elif choice == '3':
        for expense in expenses:
            print(f"{expense['category']}: {expense['amount']}")

    elif choice == '4':
        total = sum(expense['amount'] for expense in expenses)
        print(total)

    elif choice == '5':
        print(balance)

    elif choice == '6':
        for item in history:
            print(item)

    elif choice == '7':
        save_data()
        break

    elif choice == '8':
        search = input('enter category: ')

        for expense in expenses:
            if expense['category'] == search:
                print(f"{expense['category']}: {expense['amount']}")

    else:
        print('invalid choice')
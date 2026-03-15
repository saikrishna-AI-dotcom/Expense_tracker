from storage import load_expenses
from tracker import add_expense, view_expenses, total_expenses, summary_expenses

print('Welcome to the Expense Tracker!')
print('Choose one of the following options:')
print('1. Add an Expense')
print('2. View Expenses')
print('3. Calculate total Expenses')
print('4. Summary by Category')

while True:
    
    choise= input('Chose an option:')
    
    expenses=load_expenses()
    
    if choise=='1':
        add_expense(expenses)
        
    elif choise=='2':
        view_expenses(expenses)
    
    elif choise=='3':
        total_expenses(expenses)
        
    elif choise=='4':
        summary_expenses(expenses)

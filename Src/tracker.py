from datetime import date

from storage import save_expenses

from tabulate import tabulate

def add_expense(expenses):
  try: 
     amount= float(input('Enter the amount:'))
  except ValueError: print('Invalid amount. Please enter a number') 
  if amount<=0: print ('Amount must be grater than zero')
  if not amount: print('Amount cant be empty')


  category = input('Enter the Category:')
  if not category: print('Category cant be empty')
                         

  description = input('Enter the Description:')
  if not description: print('Description cant be empty')
  
  expense={
    'date':str(date.today()),
    'amount':amount,
    'Category':category,
    'Description':description
  }
  expenses.append(expense)
  save_expenses(expenses)

def view_expenses(expenses):
  rows=[]
  for e in expenses:
    rows.append([e.get('date','N/A'),e['amount'],e['Category'],e['Description']])
  print(tabulate(rows,headers=['Date','Amount','Category','Description'],tablefmt='grid'))

def total_expenses(expenses):
    total=0
    for e in expenses:
       total=total+e['amount']
    print(f'Total Expenses = {total}')

def summary_expenses(expenses):
    summary={}
    for e in expenses:
       cate=e['Category']
       amt=e['amount']
       summary[cate]=summary.get(cate,0)+amt

    rows=[]
    for x,y in summary.items():
       rows.append([x,f'${y:.2f}'])
    
    print(tabulate(rows,headers=['Category','Amount_Spent'],tablefmt='grid'))
    

               


    


   
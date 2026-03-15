import json
import os

data_dir=os.path.join(os.path.dirname(__file__),'..','data')
data_file=os.path.join(data_dir,'expenses.json')

def ensure_data_file() -> None:
    if not os.path.exists(data_dir):
        os.makedirs(data_dir, exist_ok=True)
    if not os.path.exists(data_file):
        with open(data_file,'w',encoding='utf-8') as f:
            json.dump([],f)

def save_expenses(expenses) -> None: 
     ensure_data_file()  
     with open(data_file,'w',encoding='utf-8') as f:
        json.dump(expenses, f, indent=1)

def load_expenses() -> list[dict]:
     ensure_data_file()
     with open(data_file,'r',encoding="utf-8") as f:
        try: return json.load(f)
                
        except json.JSONDecodeError:
            return []
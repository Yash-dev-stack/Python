import random

MAX_COUNT = 3
MAX_BET = 100
MIN_BET = 1

ROWS = 3
COLUMNS = 3


symbol_count = {
  "A": 2,
  "B": 4,
  "C": 6,
  "D": 8,
}

symbol_value = {
  "A": 5,
  "B": 4,
  "C": 3,
  "D": 2,
}

def check_winning(columns, lines, bet, values):
  winning = 0
  winning_lines = []
  for line in range(lines):
    symbol = columns[0][line]
    for column in columns:
      symbol_to_check = column[line]
      if symbol != symbol_to_check:
        break 
    else:
      winning = values[symbol] * bet 
      winning_lines.append(line+1)
  return winning, winning_lines
    
  

def get_slot_machine_spin(rows, cols, symbols):
  all_symbol = []
  for (symbol, symbol_count) in symbols.items():
    for _ in range(symbol_count):
      all_symbol.append(symbol)
  
  columns = []
  for _ in range(cols):
    column = []
    current_symbol = all_symbol[:]
    for _ in range(rows):
      value = random.choice(current_symbol)
      current_symbol.remove(value)
      column.append(value)
    
    columns.append(column)
  return columns
  
def print_slot_machines(columns):
  for row in range(len(columns[0])):
    for i,column in enumerate(columns):
      if i != len(columns)-1:
        print(column[row], end=" | ")
      else:
        print(column[row], end="")
        
    print()    

def get_amount():
  while True:
    amount = input("How much amount do you want to deposit? ₹")
    if amount.isdigit():
      amount = int(amount)
      if amount > 0:
        break
      else: 
        print("Enter a number greater than 0.")
    else: 
      print('Please enter a number')
  return amount

def get_the_number_of_line():
  while True:
    line = input(f"Number of line do you want to bet on (1 - {MAX_COUNT}):  ")
    if line.isdigit():
      line = int(line)
      if 0 < line <= MAX_COUNT:
        break
      else: 
        print(f"Enter a number between 1 - {MAX_COUNT}")
    else: 
      print('Please enter a number')
  return line

def get_bet():
  while True:
    amount = input("How much do you want to bet on each line:  ")
    if amount.isdigit():
      amount = int(amount)
      if MIN_BET <= amount <= MAX_BET:
        break
      else: 
        print(f"Enter a amount between {MIN_BET} - {MAX_BET}")
    else: 
      print('Please enter a number')
  return amount
  
  
def spin(balance):
  while True:
    line = get_the_number_of_line()
    bet = get_bet()
    total_bet = bet*line
    if total_bet > balance:
      print(f"You have not enough to bet. Your current balance is ₹{balance}")
    else:
      break
  print(f"Your bet on {line} line of ₹{bet} on each line is ₹{total_bet} ")
  
  slot = get_slot_machine_spin(ROWS, COLUMNS, symbol_count) 
  print_slot_machines(slot)
  winning, winning_lines = check_winning(slot, line, bet, symbol_value)
  print(f"You won {winning}")
  print(f"You won on lines {winning_lines}")
  return winning - total_bet

def main():
  print("********* WELCOME TO CASINO *********")
  balance = get_amount()
  while True:
    print(f"Your current balance is ₹{balance}")
    user_input = input("Press enter to play and (q to exit): ")
    if user_input == "q":
      break 
    balance += spin(balance) 
    if balance == 0:
      break
  
  print(f"You left with ₹{balance}")
  
      
    
  
main()
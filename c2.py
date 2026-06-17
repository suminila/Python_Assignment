#TWIST: Allowed to sell inventory you don't have, but any remaining shortage must be reported at the end as "INVALID: oversold by N" instead of returning profit.
#TRACE: first sell matches 4 units from the 10@5 lot -> profit += 12
from collections import deque
 
def solve_c2(txns):
    inventory = deque()
    profit = 0
    deficit = 0
 
    for action, qty, price in txns:
 
        if action == "buy":
            inventory.append([qty, price])
 
        else:
            remaining = qty
 
            while remaining > 0 and inventory:
                lot_qty, buy_price = inventory[0]
 
                used = min(remaining, lot_qty)
 
                profit += used * (price - buy_price)
 
                lot_qty -= used
                remaining -= used
 
                if lot_qty == 0:
                    inventory.popleft()
                else:
                    inventory[0][0] = lot_qty
 
            if remaining > 0:
                deficit += remaining
 
    if deficit > 0:
        return f"INVALID: oversold by {deficit}"
 
    return profit
 
 
n = int(input("Enter number of transactions: "))
 
txns = []
 
for i in range(n):
    action = input("Enter action (buy/sell): ")
    qty = int(input("Enter quantity: "))
    price = int(input("Enter price: "))
 
    txns.append((action, qty, price))
 
print(solve_c2(txns))
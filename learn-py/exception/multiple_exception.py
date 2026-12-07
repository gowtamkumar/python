def process_order(item, qty):
  try:
    price = {"masala": 30}[item]
    cost = price * qty
    print(f"total cost is {cost}")
  except KeyError:
    print("Sorry that chai is not on menu")
  except TypeError:
    print("Qty must be in number")
    
process_order("masala", 3)
process_order("masalaa", "two")
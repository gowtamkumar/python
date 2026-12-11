import threading
import time


def take_orders():
  for i in range(1,4):
    print(f"Taking order for #{i}")
    time.sleep(1)

def brew_chai():
  for i in range(1,4):
    print(f"Brewing chai for #{i}")
    time.sleep(2)
    


# creating threading
order_tread = threading.Thread(target=take_orders)
brew_tread = threading.Thread(target=brew_chai)

order_tread.start()
brew_tread.start()

# wait for both to finish
order_tread.join()
brew_tread.join()

print(f"All order taken and chai browred")
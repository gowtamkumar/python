import threading
import time


def prepare_chai(type_, wait_time):
  print(f"{type_} chai: brewing...")
  time.sleep(wait_time)
  print(f"{type_} chai: Ready")
  
t1 = threading.Thread(target=prepare_chai, args=("masala",  3))
t2 = threading.Thread(target=prepare_chai, args=("Genger",  4))

t1.start()
t2.start()
t1.join()
t2.join()


import threading
import time


def boil_milk():
    print(f"Boiling milk...")
    time.sleep(2)
    print(f"milk Boiled....")


def toast_bun():
    print(f"Tosting bun....")
    time.sleep(3)
    print(f"done with bun toast...")


start =  time.time()

t1 =  threading.Thread(target=boil_milk)
t2  = threading.Thread(target=toast_bun)

t1.start()
t2.start()
t1.join()
t2.join()

end = time.time()

print(f"Breakfas is ready in {end - start:.2f} seconds")
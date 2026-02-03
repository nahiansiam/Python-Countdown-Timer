# Python Countdown Timer

import time

t = int(input("Set countdown time (in seconds): "))

while t >= 0:
    print("Remaining time:", t, "seconds")
    time.sleep(1)
    t -= 1

print("Countdown finished!")
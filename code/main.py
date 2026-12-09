import os
import time
import random

print("W3B access requested")
for i in range(10):  # Runs for 10 cycles (5 seconds total)
    dots = "." * (i % 4)  # Cycles through "", ".", "..", "..."
    # The trailing spaces ("   ") clear out old dots when resetting
    print(f"\rLoading{dots}   ", end="", flush=True)
    time.sleep(0.5)

print("\rGranted          ")
print("importing assets")
numbers = list(range(1, 100))
random.shuffle(numbers)

for num in numbers:
    print(num)
  

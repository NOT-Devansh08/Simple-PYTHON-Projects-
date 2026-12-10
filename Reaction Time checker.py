import random
import time

input("Press Enter when you are ready...")
print("Wait for GO...")

# Wait a random time between 2 and 5 seconds
time.sleep(random.uniform(2, 5))

start = time.time()
input("GO! Press Enter NOW!")
reaction_time = (time.time() - start) * 1000

print(f"Your reaction time: {reaction_time:.0f} ms")

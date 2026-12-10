print("===MATH TRICK/MIND READER===")
import tkinter as tk
import random

# Pick a random answer and double it for the math trick
answer = random.randint(1, 20)
steps = [
    "1. Think of ANY whole number.",
    "2. Multiply it by 2.",
    f"3. Add {answer * 2}.",
    "4. Divide by 2.",
    "5. Subtract your original number.",
    f"Your number is {answer}!"
]

step_index = 0

def next_step(event=None):
    global step_index
    if step_index < len(steps):
        label.config(text=steps[step_index])
        step_index += 1

# Create the window
root = tk.Tk()
root.title("Mind Reader")
root.geometry("320x150")

# Show text and button
label = tk.Label(root, text="Press Enter (or click) to start!", font=("Arial", 13))
label.pack(pady=25)

button = tk.Button(root, text="Next", command=next_step)
button.pack()

# Allow pressing the Enter key to trigger next_step
root.bind("<Return>", next_step)

root.mainloop()

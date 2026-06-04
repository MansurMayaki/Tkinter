import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Greeting App")
root.geometry("300x150")

# Function must be OUTSIDE setup
def greet():
    user_name = entry.get()
    label_result.config(text=f"Hello, {user_name}!")

# UI elements
label = tk.Label(root, text="Enter your name:")
label.pack(pady=5)

entry = tk.Entry(root)
entry.pack(pady=5)

button = tk.Button(root, text="Greet", command=greet)
button.pack(pady=5)

label_result = tk.Label(root, text="")
label_result.pack(pady=5)

# Start app
root.mainloop()
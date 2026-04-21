import tkinter as tk
from tkinter import messagebox

class Customer:
    bankname = "RiteshBank"

    def __init__(self, name, balance=0.0):
        self.name = name
        self.balance = balance

    def deposit(self, amt):
        self.balance += amt
        messagebox.showinfo("Deposit", f"Balance after deposit: {self.balance}")

    def withdraw(self, amt):
        if amt > self.balance:
            messagebox.showerror("Error", "Insufficient funds.. cannot perform this operation")
        else:
            self.balance -= amt
            messagebox.showinfo("Withdraw", f"Balance after withdraw: {self.balance}")


# GUI Application
def create_app():
    root = tk.Tk()
    root.title(Customer.bankname)

    tk.Label(root, text="Welcome to " + Customer.bankname, font=("Arial", 14)).pack(pady=10)

    tk.Label(root, text="Enter your name:").pack()
    name_entry = tk.Entry(root)
    name_entry.pack()

    def start_session():
        name = name_entry.get()
        if not name:
            messagebox.showwarning("Input Error", "Please enter your name")
            return
        global customer
        customer = Customer(name)
        messagebox.showinfo("Welcome", f"Hello {name}, your account is ready!")

    tk.Button(root, text="Start Banking", command=start_session).pack(pady=5)

    tk.Label(root, text="Enter amount:").pack()
    amount_entry = tk.Entry(root)
    amount_entry.pack()

    def deposit_action():
        try:
            amt = float(amount_entry.get())
            customer.deposit(amt)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number")

    def withdraw_action():
        try:
            amt = float(amount_entry.get())
            customer.withdraw(amt)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number")

    tk.Button(root, text="Deposit", command=deposit_action).pack(pady=5)
    tk.Button(root, text="Withdraw", command=withdraw_action).pack(pady=5)
    tk.Button(root, text="Exit", command=root.quit).pack(pady=5)

    root.mainloop()


if __name__ == "__main__":
    create_app()




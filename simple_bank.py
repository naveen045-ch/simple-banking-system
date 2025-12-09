import datetime

# ---------------- DECORATOR FOR LOGGING ---------------- #
def log_operation(func):
    def wrapper(self, *args, **kwargs):
        result = func(self, *args, **kwargs)

        # Accessing private variable correctly using name-mangling
        current_balance = self._Account__balance

        with open("bank_log.txt", "a") as file:
            file.write(
                f"{datetime.datetime.now()} - {func.__name__.upper()} - "
                f"Args: {args} | Balance: {current_balance}\n"
            )
        return result
    return wrapper


# ---------------- CUSTOM EXCEPTIONS ---------------- #
class InsufficientBalanceError(Exception):
    pass


class InvalidAmountError(Exception):
    pass


# ---------------- ACCOUNT CLASS (OOP + ENCAPSULATION) ---------------- #
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance   # Encapsulated variable
        self.history = []

    def get_balance(self):
        return self.__balance

    # Deposit Money
    @log_operation
    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Deposit amount must be positive!")
        self.__balance += amount
        self.history.append(f"Deposited: ₹{amount}")
        return f"₹{amount} deposited successfully."

    # Withdraw Money
    @log_operation
    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Withdrawal amount must be positive!")
        if amount > self.__balance:
            raise InsufficientBalanceError("Insufficient balance!")
        self.__balance -= amount
        self.history.append(f"Withdrew: ₹{amount}")
        return f"₹{amount} withdrawn successfully."

    # Transaction History
    def show_history(self):
        if not self.history:
            return "No transactions yet."
        return "\n".join(self.history)


# ---------------- MAIN APP ---------------- #
def main():
    print("===== Welcome to Simple Banking System =====")
    name = input("Enter your name: ")
    account = Account(owner=name)

    while True:
        print("\nChoose an option:")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. View Balance")
        print("4. Transaction History")
        print("5. Exit")

        choice = input("Enter choice: ")

        try:
            if choice == "1":
                amt = float(input("Enter amount to deposit: "))
                print(account.deposit(amt))

            elif choice == "2":
                amt = float(input("Enter amount to withdraw: "))
                print(account.withdraw(amt))

            elif choice == "3":
                print(f"Current Balance: ₹{account.get_balance()}")

            elif choice == "4":
                print("\n--- Transaction History ---")
                print(account.show_history())

            elif choice == "5":
                print("Thank you for using the Simple Banking System!")
                break

            else:
                print("Invalid choice. Please try again.")

        except (InsufficientBalanceError, InvalidAmountError) as e:
            print("Error:", e)


# Run Program
if __name__ == "__main__":
    main()

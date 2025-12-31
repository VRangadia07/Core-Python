class MaxLimitExceededError(Exception):
    def __init__(self, message):
        super().__init__(message)


# Bank base class
class Bank:
    def __init__(self, name, max_transactions, max_amount):
        self.name = name
        self.__max_transactions = max_transactions
        self.__max_amount = max_amount
        self.__current_transactions = 0
        self.__current_amount = 0

    # encapsulate
    def get_transactions(self):
        return self.__current_transactions

    def get_amount(self):
        return self.__current_amount

    def get_max_transactions(self):
        return self.__max_transactions

    def get_max_amount(self):
        return self.__max_amount

    # remaining transaction count
    def remaining_transactions(self):
        return self.__max_transactions - self.__current_transactions

    # remaining amount limit
    def remaining_amount(self):
        return self.__max_amount - self.__current_amount

    # polymorphism withdraw
    def withdraw(self, amount):
        if self.__current_transactions >= self.__max_transactions:
            raise MaxLimitExceededError(f"{self.name} Max transaction limit exceeded")

        if self.__current_amount + amount > self.__max_amount:
            raise MaxLimitExceededError(f"{self.name} Max amount limit exceeded")

        self.__current_transactions += 1
        self.__current_amount += amount
        return f"Withdrawal of {amount} successful from {self.name}"


# HDFC Bank class
class HDFCBank(Bank):
    def __init__(self):
        super().__init__("HDFC Bank", max_transactions=3, max_amount=20000)


# AXIS Bank class
class AXISBank(Bank):
    def __init__(self):
        super().__init__("AXIS Bank", max_transactions=5, max_amount=30000)


# ATM class
class ATM:
    def __init__(self):
        self.banks = {
            "HDFC": HDFCBank(),
            "AXIS": AXISBank()
        }

    def run(self):
        while True:
            bank_choice = input("Choose a bank (HDFC/AXIS): ").upper()
            if bank_choice not in self.banks:
                print("Invalid bank choice")
                continue

            bank = self.banks[bank_choice]
            
            if bank.remaining_transactions() <= 0:
                print(f"{bank.name} Max transaction limit exceeded.")
                print("Terminating the process.")
                break
            
            if bank.remaining_amount() <= 0:
                print(f"{bank.name} Max withdrawal amount limit exceeded.")
                print("Terminating the process.")
                break
                
            # print(f"\nMax Limit Transactions: {bank.remaining_transactions()}")
            # print(f"Max Amount Limit: {bank.remaining_amount()}\n")

            try:
                amount = int(input("Enter amount to withdraw: "))
                message = bank.withdraw(amount)
                print(message)
                print(f"Remaining Transactions: {bank.remaining_transactions()}")
                print(f"Remaining Amount Limit: {bank.remaining_amount()}\n")
            except MaxLimitExceededError as e:
                print(e)
                print("Terminating the process.")
                break
            except ValueError:
                print("Invalid amount. Please enter a number.")
                continue

            next_transaction = input("\nDo you want to perform another transaction? (yes/no): ").lower()
            if next_transaction != "yes":
                print("Terminating the process.")
                break


# Main program
if __name__ == "__main__":
    atm = ATM()
    atm.run()

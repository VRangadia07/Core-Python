class BankInfo:
    def _init_(self):
        self.fn = ""
        self.ln = ""
        self.gender = ""
        self.address = ""


class BankAccount:
    def __init__(self):
        self.acno = ""
        self.amount = 0
        self.object_BankInfo = BankInfo()


class Saving(BankAccount):   
    def __init__(self):
        super().__init__()
        self.minAmount = 10000
        self.rate = 0.06   # 6%


class Current(BankAccount):  
    def __init__(self):
        super().__init__()
        self.minAmount = 5000
        self.rate = 0.0    # No interest


def validate_amount(min_amount, chances=3):
    # Validate amount with 3 chances.
    for _ in range(chances):
        amount = float(input("Enter amount: "))
        if amount >= min_amount:
            return amount
        print(f"Amount must be at least {min_amount}. Try again.")

    print("Exceeded maximum chances. Exiting.")
    exit()


def main():
    # Bank Info
    bank_info = BankInfo()
    bank_info.fn = input("Enter first name: ")
    bank_info.ln = input("Enter last name: ")
    bank_info.gender = input("Enter gender: ")
    bank_info.address = input("Enter address: ")

    # Bank Account
    bank_account = BankAccount()
    bank_account.acno = input("Enter account number: ")

    account_type = input("Select account type (saving/current): ").lower()

    # Choose account
    if account_type == "saving":
        account = Saving()
    elif account_type == "current":
        account = Current()
    else:
        print("Invalid account type.")
        exit()

    # Validate amount based on account type
    bank_account.amount = validate_amount(account.minAmount)

    # Interest Calculation
    months = int(input("Enter number of months: "))
    interest = (bank_account.amount * account.rate * months) / 12

    print("\n---- ACCOUNT SUMMARY -----")
    print(f"Name: {bank_info.fn} {bank_info.ln}")
    print(f"Gender: {bank_info.gender}")
    print(f"Address: {bank_info.address}")
    print(f"Account Number: {bank_account.acno}")
    print(f"Account Type: {account_type.capitalize()}")
    print(f"Amount: {bank_account.amount}")
    print(f"Rate: {account.rate * 100}%")
    print(f"Interest Earned: {interest:.2f}")
    


if __name__ == "__main__":
    main()

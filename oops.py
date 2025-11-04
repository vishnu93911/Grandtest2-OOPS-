class Account:
    def __init__(self, initial_balance):
        self.balance = float(initial_balance)
        self.active = True

class SavingsAccount(Account):
    def __init__(self, name, initial_balance, pin):
        super().__init__(initial_balance)
        self.name = name
        self.pin = pin
        self.active = True
        self.cheque_book_requested = False
        self.atm_card_requested = False
        self.daily_withdraw_limit = 5000

    def __str__(self):
        if self.active:
            return f"SavingsAccount(Name: {self.name}, Balance: ${self.balance:.2f}, PIN: {self.pin})"
        else:
            return "frozen"

    def checkbalance(self, pin):
        if not self.active:
            return "Account is frozen. Cannot check balance."
        if pin == self.pin:
            return f"Current Balance: ${self.balance:.2f}"
        else:
            return "Incorrect PIN."

    def deposit(self, dep_amount, pin):
        self.deposit_amount = dep_amount
        if not self.active:
            return "Account is frozen. Deposit not available."
        if pin == self.pin:
            if self.deposit_amount > 0:
                self.balance += self.deposit_amount
            else:
                return "Deposit amount should be greater than zero."
            return f"Deposit successful. New balance: ${self.balance:.2f}"
        else:
            return "Incorrect PIN."

    def withdraw(self, withdraw_amt, pin):
        self.withdraw_amount = withdraw_amt
        if not self.active:
            return "Account is frozen. Withdraw not available."
        if pin == self.pin:
            if self.withdraw_amount > self.daily_withdraw_limit:
                return f"Withdrawal amount exceeds daily limit of ${self.daily_withdraw_limit}."
            if self.withdraw_amount <= self.balance:
                self.balance -= self.withdraw_amount
                return f"Withdrawal successful. New balance: ${self.balance:.2f}"
            else:
                return "Insufficient funds."
        else:
            return "Incorrect PIN."

    def freeze(self):
        if not self.active:
            return "Account is already frozen."
        self.active = False
        return "Account has been frozen."

    def unfreeze(self):
        if self.active:
            return "Account is already active."
        self.active = True
        return "Account has been reactivated."

    def atm_card(self):
        if self.atm_card_requested:
            return "ATM card already requested."
        else:
            self.atm_card_requested = True
            return "ATM card request approved."

    def request_cheque_book(self):
        if self.cheque_book_requested:
            return "Cheque book already requested."
        else:
            self.cheque_book_requested = True
            return "Cheque book request approved."

class BusinessAccount(Account):
    def __init__(self, business_name, initial_balance, loan_limit=100000):
        super().__init__(initial_balance)
        self.business_name = business_name
        self.loan_limit = loan_limit
        self.loan_taken = 0
        self.cheque_book_requested = False

    def __str__(self):
        status = "Active" if self.active else "Inactive"
        return (f"BusinessAccount(Business: {self.business_name}, "
                f"Balance: ${self.balance:.2f}, LoanLimit: ${self.loan_limit}, "
                f"LoanTaken: ${self.loan_taken}, Status: {status})")

    def check(self):
        if not self.active:
            return "Account is inactive. Cannot check balance."
        return f"Business account balance: ${self.balance:.2f}"

    def withdraw(self, withdraw_amt):
        overdraft_limit = 2000
        if not self.active:
            return "Account is inactive. Cannot withdraw."
        if withdraw_amt <= (self.balance + overdraft_limit):
            self.balance -= withdraw_amt
            return f"Withdrew ${withdraw_amt}. New balance: ${self.balance:.2f}"
        else:
            return "Withdrawal amount exceeds overdraft limit."

    def cheque_book_request(self):
        if self.cheque_book_requested:
            return "Cheque book already requested."
        else:
            self.cheque_book_requested = True
            return "Cheque book request approved."

    def request_loan(self, loan_amt):
        self.loan = loan_amt
        if not self.active:
            return "Account is inactive. Cannot request a loan."
        if self.loan <= 0:
            return "Invalid loan amount."
        if self.loan <= self.loan_limit:
            self.loan_taken += self.loan
            self.balance += self.loan
            return f"Loan approved for ${self.loan}. New balance: ${self.balance:.2f}"
        else:
            return f"Loan request denied. Amount exceeds limit of ${self.loan_limit}."

print("\n--- Savings Account Tests ---")
s = SavingsAccount("Vishnu", 1000, 1234)
print(s.checkbalance(1234))
print(s.checkbalance(9999))
print(s.withdraw(200, 1234))
print(s.withdraw(7000, 1234))
print(s.withdraw(5000, 9999))
print(s.deposit(500, 1234))
print(s.deposit(-100, 1234))
print(s.atm_card())
print(s.atm_card())
print(s.request_cheque_book())
print(s.request_cheque_book())
print(s.freeze())
print(s.withdraw(100, 1234))
print(s.unfreeze())
print(s.withdraw(100, 1234))
print(s)

print("\n--- Business Account Tests ---")
b = BusinessAccount("Sandeep", 5000, loan_limit=10000)
print(b.check())
print(b.withdraw(4000))
print(b.withdraw(8000))
print(b.request_loan(6000))
print(b.request_loan(12000))
print(b.cheque_book_request())
print(b.cheque_book_request())
print(b)

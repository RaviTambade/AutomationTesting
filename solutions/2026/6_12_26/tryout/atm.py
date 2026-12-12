
# ==========================================
# ATM APPLICATION
# Transflower Python Programming Lab
# ==========================================

# Initial account information
account = {
    "card_number": "1234567890",
    "pin": "1234",
    "balance": 10000.00
}



transaction_history = []


# 1. Insert ATM Card
def insertCard():
    print("\n================================")
    print("       WELCOME TO TRANSFLOWER ATM")
    print("================================")

    card_number = input("Please insert your card (enter card number): ")

    if card_number == account["card_number"]:
        print("Card accepted successfully!")
        return True

    print("Invalid card. Please try again.")
    return False


# 2. Verify PIN
def verifyPIN():
    attempts = 3

    while attempts > 0:
        pin = input("Enter your 4-digit PIN: ")

        if pin == account["pin"]:
            print("PIN verified successfully!")
            return True

        attempts -= 1
        print("Incorrect PIN!")
        print("Attempts remaining:", attempts)

    print("Your card is blocked for this session.")
    return False


# 3. Check Account Balance
def checkBalance():
    balance = account["balance"]

    print("\n---------- ACCOUNT BALANCE ----------")
    print("Available Balance: Rs.", balance)

    transaction_history.append(
        ("Balance Enquiry", 0, balance)
    )


# 4. Withdraw Money
def withdrawMoney():
    amount = float(input("Enter withdrawal amount: Rs. "))

    if amount <= 0:
        print("Invalid withdrawal amount.")
        return

    if amount > account["balance"]:
        print("Insufficient account balance.")
        return

    if amount % 100 != 0:
        print("Please enter an amount in multiples of Rs. 100.")
        return

    account["balance"] -= amount

    print("Please collect your cash.")
    print("Remaining Balance: Rs.", account["balance"])

    transaction_history.append(
        ("Cash Withdrawal", amount, account["balance"])
    )


# 5. Deposit Money
def depositMoney():
    amount = float(input("Enter deposit amount: Rs. "))

    if amount <= 0:
        print("Invalid deposit amount.")
        return

    account["balance"] += amount

    print("Money deposited successfully!")
    print("Updated Balance: Rs.", account["balance"])

    transaction_history.append(
        ("Cash Deposit", amount, account["balance"])
    )


# 6. Print Transaction Receipt
def printReceipt():
    print("\n================================")
    print("       TRANSFLOWER ATM RECEIPT")
    print("================================")

    print("Transaction Details:")

    if not transaction_history:
        print("No transactions performed.")
    else:
        for transaction in transaction_history:
            print("--------------------------------")
            print("Transaction:", transaction[0])
            print("Amount: Rs.", transaction[1])
            print("Balance: Rs.", transaction[2])

    print("--------------------------------")
    print("Final Balance: Rs.", account["balance"])
    print("Thank you for banking with us!")
    print("================================")





# Main Application
def main():

    if not insertCard():
        return

    if not verifyPIN():
        return

    while True:

        print("\n========== ATM MENU ==========")
        print("1. Check Balance")
        print("2. Withdraw Money")
        print("3. Deposit Money")
        print("4. Print Receipt")
        print("5. Exit")
        print("==============================")

        choice = input("Enter your choice: ")

        if choice == "1":
            checkBalance()

        elif choice == "2":
            withdrawMoney()

        elif choice == "3":
            depositMoney()

        elif choice == "4":
            printReceipt()

        elif choice == "5":
            print("Thank you! Please collect your card.")
            break

        else:
            print("Invalid choice. Please try again.")


# Application Entry Point
if __name__ == "__main__":
    main()

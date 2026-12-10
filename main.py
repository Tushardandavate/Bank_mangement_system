import json
import random
import string
from pathlib import Path


class Bank:

    # Database path
    database = 'data.json'

    # Load database
    data = []

    try:
        if Path(database).exists():
            with open(database, 'r') as fs:
                data = json.load(fs)
        else:
            print("Database file does not exist. Creating a new database.")
            data = []

    except Exception as err:
        print(f"An exception occurred: {err}")
        data = []

    # Update JSON database
    @classmethod
    def __update(cls):
        with open(cls.database, 'w') as fs:
            json.dump(cls.data, fs, indent=4)

    # Generate unique account number
    @classmethod
    def __accountgenerate(cls):

        while True:
            alpha = random.choices(string.ascii_letters, k=4)
            num = random.choices(string.digits, k=3)
            spechar = random.choices("!@#$%^&*", k=1)

            account_id = alpha + num + spechar

            random.shuffle(account_id)

            accountNo = "".join(account_id)

            if not any(i['accountNo'] == accountNo for i in cls.data):
                return accountNo

    # Find user account
    def __find_user(self):

        accountNo = input("Please enter your account number: ")
        pin = input("Please enter your PIN: ")

        userdata = [
            i for i in Bank.data
            if i['accountNo'] == accountNo and str(i['pin']) == pin
        ]

        return userdata

    # Create account
    def createAccount(self):

        try:
            info = {
                "name": input("Enter your name: "),
                "age": int(input("Tell your age: ")),
                "email": input("Enter your email: "),
                "pin": input("Enter your 4 digit PIN: "),
                "accountNo": Bank.__accountgenerate(),
                "balance": 0
            }

            if info['age'] < 18:
                print("Sorry, you must be 18 or above.")

            elif len(info['pin']) != 4 or not info['pin'].isdigit():
                print("PIN must contain exactly 4 digits.")

            elif not info['name'].strip():
                print("Name cannot be empty.")

            elif not info['email'].strip():
                print("Email cannot be empty.")

            else:

                Bank.data.append(info)

                Bank.__update()

                print("\nAccount created successfully!")

                print("Name:", info['name'])
                print("Age:", info['age'])
                print("Email:", info['email'])
                print("Account Number:", info['accountNo'])
                print("Balance:", info['balance'])

                print("\nPlease note down your account number.")

        except ValueError:
            print("Please enter a valid age.")

    # Deposit money
    def deposit_money(self):

        userdata = self.__find_user()

        if not userdata:
            print("Sorry, no account found.")

        else:

            try:
                amount = int(input("Enter amount to deposit: "))

                if amount <= 0 or amount > 10000:
                    print("Please deposit an amount between 1 and 10000.")

                else:

                    userdata[0]['balance'] += amount

                    Bank.__update()

                    print("Amount deposited successfully!")
                    print("Available balance:", userdata[0]['balance'])

            except ValueError:
                print("Please enter a valid amount.")

    # Withdraw money
    def withdraw_money(self):

        userdata = self.__find_user()

        if not userdata:
            print("Sorry, no account found.")

        else:

            try:
                amount = int(input("Enter amount to withdraw: "))

                if amount <= 0:
                    print("Please enter a valid amount.")

                elif userdata[0]['balance'] < amount:
                    print("Sorry, you don't have enough money.")

                else:

                    userdata[0]['balance'] -= amount

                    Bank.__update()

                    print("Amount withdrawn successfully!")
                    print("Available balance:", userdata[0]['balance'])

            except ValueError:
                print("Please enter a valid amount.")

    # Show account details
    def show_details(self):

        userdata = self.__find_user()

        if not userdata:
            print("No such account found.")

        else:

            print("\n----- Account Details -----")

            for key, value in userdata[0].items():

                if key == 'pin':
                    continue

                print(f"{key}: {value}")

            print("---------------------------")

    # Update account details
    def update_details(self):

        userdata = self.__find_user()

        if not userdata:
            print("No such user found.")

        else:

            print("\nYou cannot change age, account number and balance.")

            print("Leave the field empty if you don't want to change it.")

            newdata = {

                "name": input("Enter your new name: "),

                "email": input("Enter your new email: "),

                "pin": input("Enter your new 4 digit PIN: ")

            }

            # Keep old name if empty
            if newdata['name'] == "":
                newdata['name'] = userdata[0]['name']

            # Keep old email if empty
            if newdata['email'] == "":
                newdata['email'] = userdata[0]['email']

            # Keep old PIN if empty
            if newdata['pin'] == "":
                newdata['pin'] = userdata[0]['pin']

            # Validate new PIN
            elif len(newdata['pin']) != 4 or not newdata['pin'].isdigit():

                print("PIN must contain exactly 4 digits.")
                return

            # Preserve unchanged details
            newdata['age'] = userdata[0]['age']

            newdata['accountNo'] = userdata[0]['accountNo']

            newdata['balance'] = userdata[0]['balance']

            # Update existing information
            for key in newdata:

                if newdata[key] != userdata[0][key]:

                    userdata[0][key] = newdata[key]

            Bank.__update()

            print("Account details updated successfully!")

    # Delete account
    def deleteAccount(self):

        userdata = self.__find_user()

        if not userdata:
            print("No such account exists.")

        else:

            check = input(
                "Press Y if you actually want to delete the account "
                "or N to cancel: "
            )

            if check.lower() == 'n':

                print("Account deletion cancelled.")

            elif check.lower() == 'y':

                Bank.data.remove(userdata[0])

                Bank.__update()

                print("Account deleted successfully!")

            else:

                print("Invalid choice. Account not deleted.")


# Create Bank object
user = Bank()


# Menu-driven application
while True:

    print("\n========== BANK MANAGEMENT SYSTEM ==========")

    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Show Account Details")
    print("5. Update Account Details")
    print("6. Delete Account")
    print("7. Exit")

    print("============================================")

    try:

        check = int(input("Enter your choice: "))

        if check == 1:

            user.createAccount()

        elif check == 2:

            user.deposit_money()

        elif check == 3:

            user.withdraw_money()

        elif check == 4:

            user.show_details()

        elif check == 5:

            user.update_details()

        elif check == 6:

            user.deleteAccount()

        elif check == 7:

            print("Thank you for using our banking system!")
            break

        else:

            print("Invalid choice. Please select between 1 and 7.")

    except ValueError:

        print("Please enter a valid number.")
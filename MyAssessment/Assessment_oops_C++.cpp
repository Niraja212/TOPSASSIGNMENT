#include <iostream>
#include <ctime>   // for date and time
using namespace std;

class ATM {
private:
    int pin;
    double balance;

public:
    // Constructor
    ATM() {
        pin = 12345;
        balance = 20000; // Present balance
    }

    // Function to display date and time
    void showDateTime() {
        time_t now = time(0);
        char* dt = ctime(&now);
        cout << "Current Date & Time: " << dt << endl;
    }

    // Welcome screen
    void welcomeScreen() {
        cout << "==============================" << endl;
        cout << "   WELCOME TO ATM MACHINE     " << endl;
        cout << "==============================" << endl;
        showDateTime();
        cout << "\n1. Enter PIN\n2. Help\n3. Exit\n";
    }

    // Help screen
    void helpScreen() {
        cout << "\n---- HELP SCREEN ----" << endl;
        cout << "1. Enter your 5-digit ATM PIN.\n";
        cout << "2. You have only ONE attempt.\n";
        cout << "3. After login, you can deposit, withdraw, or check balance.\n";
    }

    // Menu after login
    void menu() {
        int choice;
        do {
            cout << "\n---- ATM MENU ----" << endl;
            cout << "1. Deposit\n2. Withdraw\n3. Check Balance\n4. Exit\n";
            cout << "Enter choice: ";
            cin >> choice;

            switch (choice) {
                case 1:
                    deposit();
                    break;
                case 2:
                    withdraw();
                    break;
                case 3:
                    checkBalance();
                    break;
                case 4:
                    cout << "Thank you for using ATM.\n";
                    break;
                default:
                    cout << "Invalid choice!\n";
            }
        } while (choice != 4);
    }

    // Deposit function
    void deposit() {
        double amount;
        cout << "Enter amount to deposit: ";
        cin >> amount;

        cout << "Initial Balance: Rs. 60000\n";
        balance += amount;

        cout << "Amount Deposited: Rs. " << amount << endl;
        cout << "Current Balance: Rs. " << balance << endl;
    }

    // Withdraw function
    void withdraw() {
        double amount;
        cout << "Enter amount to withdraw: ";
        cin >> amount;

        if (amount > balance) {
            cout << "Unsuccessful Withdrawal! Insufficient balance.\n";
        } else {
            balance -= amount;
            cout << "Withdrawal Successful!\n";
            cout << "Remaining Balance: Rs. " << balance << endl;
        }
    }

    // Check balance
    void checkBalance() {
        cout << "Current Balance: Rs. " << balance << endl;
    }

    // PIN verification (only one attempt)
    void enterPin() {
        int userPin;
        cout << "Enter ATM PIN: ";
        cin >> userPin;

        if (userPin == pin) {
            cout << "PIN correct!\n";
            menu();
        } else {
            cout << "Incorrect PIN! Exiting...\n";
        }
    }
};

// Main function
int main() {
    ATM atm;
    int choice;

    atm.welcomeScreen();
    cout << "Enter your choice: ";
    cin >> choice;

    switch (choice) {
        case 1:
            atm.enterPin();
            break;
        case 2:
            atm.helpScreen();
            break;
        case 3:
            cout << "Exiting...\n";
            break;
        default:
            cout << "Invalid choice!\n";
    }

    return 0;
}

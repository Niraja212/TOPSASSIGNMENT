#include <stdio.h>
#include<conio.h>

int main() {
    int choice, quantity;
    char more;
    float totalBill = 0;

    do {
        
        printf("\n====== FOOD MENU ======\n");
        printf("1. Burger  - Rs. 100\n");
        printf("2. Pizza   - Rs. 200\n");
        printf("3. Pasta   - Rs. 150\n");
        printf("4. Sandwich- Rs. 80\n");
        printf("5. Coffee  - Rs. 50\n");

        printf("Enter your choice (1-5): ");
        scanf("%d", &choice);

        printf("Enter quantity: ");
        scanf("%d", &quantity);

        if (choice == 1) {
            totalBill += 100 * quantity;
        }
        else if (choice == 2) {
            totalBill += 200 * quantity;
        }
        else if (choice == 3) {
            totalBill += 150 * quantity;
        }
        else if (choice == 4) {
            totalBill += 80 * quantity;
        }
        else if (choice == 5) {
            totalBill += 50 * quantity;
        }
        else {
            printf("Invalid choice!\n");
        }

        printf("Do you want to order more? (y/n): ");
        scanf(" %c", &more);  

    } while (more == 'y' || more == 'Y');

    printf("\n====== FINAL BILL ======\n");
    printf("Total Amount to Pay: Rs. %.2f\n", totalBill);

    printf("Thank you for your order!\n");

    return 0;
}

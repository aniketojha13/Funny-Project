#include <stdio.h>
#include <stdlib.h>
#include <time.h>

int main()
{
    // Initialize random number generator
    srand(time(0));

    // Generate random number between 1 and 100
    printf("\n*** WELCOME TO NO. GUESSING GAME ***\n  Enter the no. between 1 and 100\n");
    int randomNumber = (rand() % 100) + 1;
    int no_of_guesses = 0;
    int guessed_number;

    // Print the random number
    // printf("Random Number: %d\n", randomNumber);

    do
    {
        printf("\nGuess the number: ");
        scanf("%d", &guessed_number);
        if(guessed_number>randomNumber){
            printf("\nLower number please!\n");
        }
        else if(guessed_number<randomNumber){
            printf("\nHigher number please!\n");
        }
        else{
            printf("Congrats!!\n");
        }
        no_of_guesses++;

    } while (guessed_number != randomNumber);
}
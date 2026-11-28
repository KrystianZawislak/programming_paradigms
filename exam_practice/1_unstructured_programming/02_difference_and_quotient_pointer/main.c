#include <stdio.h>

int difference_and_quotient(int a, int b, int* pointer){
    *pointer = a / b;
    return a - b;
}

int main(void){
    int quotient;
    //printf("%d, %d", difference_and_quotient(10, 5, &quotient), quotient);
    printf("%d, %d", quotient, difference_and_quotient(10, 5, &quotient));

    return 0;
}
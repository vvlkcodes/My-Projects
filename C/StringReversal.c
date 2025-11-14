// Problem Statement: String Reversal using stack!

#include <stdio.h>
#include <string.h>
#include <stdlib.h>

// Define a global stack
char *arr;
int top = -1;
int size;
// This is the only global stack variable

// Stack functions
int isFull() {
    return top == size - 1;
}

int isEmpty() {
    return top == -1;
}

void push(char ch) {
    if (!isFull()) {
        arr[++top] = ch;
    }else{
        printf("Over Flow");
    }
}

char pop() {
    if (!isEmpty()) {
        return arr[top--];
    }else{
        printf("Under Flow");
    }
    return '\0';
}

// Reverse string using stack
void reverseString(char str[]) {
    int len = strlen(str);

    // Initialize stack
    size = len;
    arr = (char*)malloc(size * sizeof(char));

    // Push all characters
    for (int i = 0; i < len; i++) {
        push(str[i]);
    }

    // Pop back into string
    for (int i = 0; i < len; i++) {
        str[i] = pop();
    }

    // Free dynamically allocated memory
    free(arr);
}

int main() {
    char str[1000];

    printf("Enter a string: ");
    fgets(str, sizeof(str), stdin);

    reverseString(str);

    printf("Reversed string: %s", str);
    return 0;
}

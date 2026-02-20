#include<stdio.h>

void insertionSort(int* arr, int size) {
    // this is like placing a card at its correct place
    // how this is done: compare it to previous card and if smaller move it to that place and repeat
    // since starting from the second card, the previous cards will be in sorted order
    for(int i=1; i<size; i++){
        // need to compare this element
        int k = i;
        while(k > 0 && arr[k] < arr[k-1]) {
            // need to swap these elements
            int element = arr[k-1];
            arr[k-1] = arr[k];
            arr[k] = element;
            k--;
        }
    }
}

int main() {
    int arr[] = {64, 34, 25, 12, 22, 11, 90};
    int size = sizeof(arr) / sizeof(arr[0]);

    insertionSort(arr, size);

    for(int i=0; i<size; i++) {
        printf("%d ", arr[i]);
    }
}
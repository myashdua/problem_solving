#include<stdio.h>
#include<stdlib.h>

void swap(int *x, int *y) {
    int temp;
    temp = *x;   // Store the value pointed to by x
    *x = *y;    // Overwrite the value pointed to by x with the value pointed to by y
    *y = temp;   // Overwrite the value pointed to by y with the original value from temp
}

int partition(int* arr, int start, int end, int index) {
    int itr = start;
    int element = arr[index];

    // moving the pivot to the end so that can itr the rest of the array, helpful after as need to place pivot element just after the itr
    // if don't do that, possible that we replace the pivot element with some other element, hence will not get the correct index of the pivot element to remove from further quick sort
    swap(&arr[end], &arr[index]);

    for(int i=start; i<=end; i++) {
        if(arr[i] < element) {
            // now this could be in the left of the pivotIndex, also could be on the right
            swap(&arr[i], &arr[itr]);
            itr++;
        }
    }
    // now placing the pivot element just after the ones smaller that it
    swap(&arr[itr], &arr[end]);

    return itr;
}

void quickSort(int* arr, int start, int end) {
    // need to pick a random element and then place all the elements smaller than this random element on its left and all greater on its right
    // this will place this random element at its correct position (O(n))
    // then need to do this recursively for all the other elements

    // base case
    if(start>=end) return;


    // choosing random element
    int pivotIndex = start + rand() % (end-start+1);
    pivotIndex = partition(arr, start, end, pivotIndex); 

    // so we know that this pivotIndex is the index of the pivot element which is at its right place in the sorted array

    // now same process on the left and right of pivot
    quickSort(arr, start, pivotIndex-1);
    quickSort(arr, pivotIndex+1, end);

}

/*
    * the above algorithm will not perform well in case where most of the elements are same or every element is same.
    * then it will turn to O(n2) from O(nlogn)
    * for that can use dutch national flag algorithm to divide the array into 3 parts smaller, equal, larger then apply quick sort only on smaller and larger part.
*/

void partition3Way(int* arr, int start, int end, int index, int* lessThan, int* greaterThan){
    int element = arr[index]; // this is the pivot element

    // mid is the one which will be used to traverse the array
    // low will be used to maintain the elements lower than the pivot element(low basically tells the next location to put this kind of element)
    // high will be used to maintain the elements higher than the pivot element(high basically tells the next location to put this kind of element)
    // automatically all the elements in the middle will be equal to pivot element
    int low = start, mid = start, high = end;

    while(mid <= high) {
        if(arr[mid] < element) {
            swap(&arr[mid++], &arr[low++]);
            // can increase mid here because either low is <= mid, if equal then doesn't matter, if < then it means there are elements in between which are equal to pivot element
            // so if getting element lower than pivot, can swap with mid and the element mid will get will be equal to pivot element
        }
        else if(arr[mid] == element) {
            mid++;
        }
        else {
            swap(&arr[mid], &arr[high--]);
            // cannot increae mid here because don't know the element which is coming here after swapping with high
            // could be lower, equal or higher than the pivot element
        }
    }
    // now return the starting and ending of the equal section to remove from quicksort, but cannot return multiple things so sending their addresses instead   
    *lessThan = low-1; // index where smaller section is ending
    *greaterThan = mid; // indes where higher section is starting
}

void quickSort3Way(int* arr, int start, int end) {
    // base case
    if(start >= end) return;

    // rec case
    // getting the randome element index
    int pivotIndex = start + rand() % (end-start+1);

    int lessThan, greaterThan;
    partition3Way(arr, start, end, pivotIndex, &lessThan, &greaterThan);
    // all the elements in between lessThan and greaterThan are equal to pivot element.
    quickSort3Way(arr, start, lessThan);
    quickSort3Way(arr, greaterThan, end);
}

/*
    * there is a better way to pick a pivot element
    * instead of picking a random element better to pick some sort of a median element
*/

int main() {
    int arr[] = {64, 34, 25, 12, 22, 11, 90, 75, 66, 67, 68};
    int size = sizeof(arr) / sizeof(arr[0]);

    // quickSort(arr, 0, size-1);
    quickSort3Way(arr, 0, size-1);

    for(int i=0; i<size; i++) {
        printf("%d ", arr[i]);
    }
}


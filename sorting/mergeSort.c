#include<stdio.h>

void merge(int* arr, int start, int mid, int end) {
    // will traverse both parts and put the elements in sorted order in the temp array
    int temp[end-start+1];

    int left=start, right=mid+1, kItr=0;

    while(left <= mid && right <= end) {
        if(arr[left] > arr[right]) {
            temp[kItr++] = arr[right++];
        }
        else {
            temp[kItr++] = arr[left++];
        }
    }

    while(left <= mid) temp[kItr++] = arr[left++];
    while(right <= end) temp[kItr++] = arr[right++];

    // putting the temp values to original array
    for(int i = start; i <= end; i++) {
        arr[i] = temp[i-start];
    }
}

void betterMerge(int* arr, int start, int mid, int end) {
    int temp[end-start+1];

    int left  = start, right=mid+1, kItr=0;

    // need to fill the temp array until both are traversed
    while(left <=mid || right <= end) {
        // there could be a possiibiliyt could not compare to another array if lengths are different
        // this right <= end condition: when this is encountered this means atleast left part is active
        // if right part not active, right<=end will fail and then else block will be executed
        // else if both the parts are active then compare
        // its like when to take from right-> when left does not exist or when it exist and right exist compare
        // its not like right will always exist if left is existing so making sure first right exists and if exists the element is smaller that the left
        if (left > mid || (right <= end && arr[right] < arr[left])) {
            temp[kItr++] = arr[right++];
        }
        else{
            temp[kItr++] = arr[left++];
        }
    }

    // putting the temp values to original array
    for(int i = start; i <= end; i++) {
        arr[i] = temp[i-start];
    }
}

void mergeSort(int* arr, int start, int end) {
    // base case
    if (start >= end) return;

    // rec case
    int mid = start + (end-start)/2;
    // expecting recursion to divide the array into 2 parts and then returning the sorting them
    mergeSort(arr, start, mid);
    mergeSort(arr, mid+1, end);
    // merge(arr, start, mid, end);
    betterMerge(arr, start, mid, end);
}

int main() {
    int arr[] = {64, 34, 25, 12, 22, 11, 90};
    int size = sizeof(arr) / sizeof(arr[0]);
    mergeSort(arr, 0, size-1);


    for(int i = 0; i<size; i++) {
        printf("%d ", arr[i]);
    }
}
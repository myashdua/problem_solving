#include<iostream>
#include<cmath>

using namespace std;

// O(N) for 1 number
bool isPrime(int number) {
    if(number == 1) return false; // neither prime nor composite
    if(number == 2) return true;

    // prime number should have more than 2 factors(so apart from 1 and the number itself someone should divide this number)
    for(int i=0; i<number; i++) {
        if(number % i == 0) {
            // i divides number
            return false;
        }
    }
    return true;
}

/**
 * till what number can we get divisors of a number N?
 * 2,3 ....... N**1/2 ........N
 * for eg lets say N is 36
 * 2,3,4,6,9,12,18
 * for 2 18 should be there so if checked 2 and not divisible no need to check for 18
 * similarly for (3,12), (4,9), (6,6)
 * since divisors occur in pair there is no need to go till N-1 to check if number is prime or not
 * basically if having divisor greater than N**1/2 there will be a divisor smaller than N**1/2 which couples with other divisor(greater than N**1/2) to give N
 * can go till N**1/2 and check 
 */

int getSquareRoot(int number) {
    // returns the largets integer number which is closest or equal to square root of a number
    int res = 1;
    while(res * res <= number) {
        res++;
    }
    return res-1;
}

bool isPrimeOptiim(int number) {
    if(number == 1) return false;
    if(number == 2) return true;

    int squareRoot = getSquareRoot(number);

    // can also use cmath lib
    // int squareRoot = sqrt(number); // returns a double value which is casted to integer
    // int squareRoot = pow(number, 0.5); // returns a double value which is casted to integer

    for(int i=2; i<squareRoot; i++) {
        if (number % i == 0) {
            cout << "Number " << number << "is divisible by " << i << "\n";
            return false;
        }
    }
    return true;
}

/**
 * prime sieve: the above algorithm takes O(N**1/2). if given N queries then O(N**3/2)
 * if N is 10**6 then around 10**9 this can give tle.
 * so if around 10**6 queries the above algo will fail
 * 
 * This is where prime seive comes into picture
 * Lets say need to find all the prime numbers b/w 1 to N, loop will fail bcz of above reason
 * 
 * Algorithm:
 * **********
 * create an array of 1 to N number and lets say initially all the numbers prime.
 * starting from 2, since marked as prime, this is prime, mark all its multiples as not prime.
 * so got to 3, marked as prime, mark all the multiples as not prime.
 * this goes on.
 * 
 * 
 * Optimization 1:
 * ***************
 * lets optimize the marking all the multiples of a number
 * say lets reach at 5, now need to mark all its multiples as not prime, so will go 10, 15...
 * but for 10, 2 would have already marked it as not prime
 * similarly for 15, 3 would have already marked it as not prime
 * So can directly start from N*N to mark all the multiples
 * 
 * Optimization 2:
 * ***************
 * can altogether remove even numbers to check if prime or not since 2 when reached will also makr them as composite.
 * 
 * Time complexity:
 * ****************
 * O(N log long N), approximately linear O(N) 
 */

void primeSieve(int *p) {
    // making all the odd numbers as prime initially
    for(int i=3; i<=1000000; i+=2) {
        p[i] = 1;
    }
    // also making 2 as prime
    p[2] = 1;
    // no need to check for even numbers
    for(int i=3; i<=1000000; i+=2) {
        if(p[i]) {
            // this number is prime, marking all the multiples of it from i**2 as composite
            for(long long k = (long long)i*i; k<=1000000; k+=i) {
                p[k] = 0;
            }
        }
    }

    return;
}

int main() {
    // int number = 37;
    // bool prime = isPrimeOptiim(number);
    // cout << "prime: " << (bool)prime;

    // need to get all the prime numbers b/w 1 and n(user input)
    int n;
    cin >> n;

    // making the array static to avoid stack overflow limit of 1mb, moving it up to data segment
    static int p[1000001] = {0}; // no one is prime initially
    primeSieve(p);

    for(int i=0; i<=n; i++){
        if(p[i]) cout << i << " ";
    }

}
#include <iostream>
#include <ctime>
using namespace std;

int main() {
    int n, rev = 0, rem;

    cout << "Enter a positive number: ";
    cin >> n;

    clock_t start = clock();

    while (n > 0) {
        rem = n % 10;
        rev = rev * 10 + rem;
        n = n / 10;
    }

    clock_t end = clock();
    double timeTaken = double(end - start) / CLOCKS_PER_SEC;

    cout << "Reversed number: " << rev << endl;
    cout << "Time taken: " << timeTaken << " seconds" << endl;

    return 0;
}

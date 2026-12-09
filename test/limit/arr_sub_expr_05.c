int foo() {
    return 0;
}

int main() {
    int arr[ 1 ];

    foo()[ arr ] = 1; // Error

    return 0;
}

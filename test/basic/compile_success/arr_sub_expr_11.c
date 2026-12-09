int* foo() {
    static int arr[ 1 ] = {};

    return arr;
}

int main() {
    int x = foo()[ 0 ];

    return 0;
}

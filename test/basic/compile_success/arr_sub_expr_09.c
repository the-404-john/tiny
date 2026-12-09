int* foo() {
    static int arr[ 1 ];

    return arr;
}

int main() {
    foo()[ 0 ] = 1;

    return 0;
}

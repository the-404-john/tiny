int* foo() {
    static int arr[ 1 ] = {};

    return arr;
}

int main() {
    int x = 0[ foo() ];

    return 0;
}

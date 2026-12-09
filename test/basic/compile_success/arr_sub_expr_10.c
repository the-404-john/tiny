int* foo() {
    static int arr[ 1 ];

    return arr;
}

int main() {
    0[ foo() ] = 1;

    return 0;
}

int foo() {
    return 0;
}

int main() {
    int arr[ 1 ];

    arr[ foo() ] = 1;

    return 0;
}

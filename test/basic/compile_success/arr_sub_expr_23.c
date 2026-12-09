int foo() {
    return 0;
}

int main() {
    int arr[ 1 ];

    int x = arr[ foo() ];

    return 0;
}

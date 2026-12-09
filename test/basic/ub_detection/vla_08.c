int foo() {
    return -1;
}

int main() {
    int arr[ foo() ] = {};

    return 0;
}

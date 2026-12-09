int foo() {
    return 0;
}

int main() {
    int arr[ foo() ] = {};

    return 0;
}

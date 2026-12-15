int* foo() {
    int x;
    return &x;
}

int main() {
    int *x = foo();

    return 0;
}

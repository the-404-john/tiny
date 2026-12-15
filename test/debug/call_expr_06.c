int* foo() {
    static int x;
    return &x;
}

int main() {
    int x = 0;
    int *y = nullptr;

    y = foo();
    y = &x;

    return 0;
}

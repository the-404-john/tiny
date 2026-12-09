int* foo() {
    static int *arr = (static int[]){ 1, 2, 3, 4 };
    return arr;
}

int main() {
    int *x = foo();

    return 0;
}

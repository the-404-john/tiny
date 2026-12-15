int foo() {
    return 3;
}

int main() {
    enum { X = foo() }; // Error

    return 0;
}

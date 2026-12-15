int foo() {
    return 3;
}

int main() {
    static int x = foo(); // Error
    return 0;
}

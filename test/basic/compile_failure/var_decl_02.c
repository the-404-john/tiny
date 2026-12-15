int foo() {
    return 3;
}

int main() {
    int y = 0;
    static int x = y; // Error

    return 0;
}

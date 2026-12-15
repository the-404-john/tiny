int main() {
    struct A;

    struct B {
        struct A; // Error
    };

    return 0;
}

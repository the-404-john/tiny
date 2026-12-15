int main() {
    struct A {
        int x;
    };

    struct B : A { // Error
        int y;
    }

    return 0;
}

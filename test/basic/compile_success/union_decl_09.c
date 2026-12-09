union A;
union B;

union A {
    union B *ptr;
};

union B {
    union A *ptr;
};

int main() {
    union A x = { .ptr = nullptr };

    return 0;
}

struct A;
struct B;

struct A {
    struct B *ptr;
};

struct B {
    struct A *ptr;
};

int main() {
    struct A x = { .ptr = nullptr };

    return 0;
}

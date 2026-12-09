struct A {
    int x;
    int y;
};

struct B {
    int x;
    int y;
};

struct A foo() {
    struct B x = { .x = 0, .y = 1 };
    return x;
}

int main() {
    return 0;
}

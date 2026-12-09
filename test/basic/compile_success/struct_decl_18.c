struct A {
    int x;
    int y;
};

struct B {
    int z;
    struct A a;
};

int main() {
    struct B x = { .z = 0, .a = { .x = 1, .y = 2 } };

    return 0;
}

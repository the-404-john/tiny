struct A {
    int x;
    int y;
};

struct B {
    int z;
    struct A a;
};

int main() {
    struct B x = { .z = 0, .a.x = 0, .a.y = 1 };

    return 0;
}

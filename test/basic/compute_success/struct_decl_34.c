struct A {
    int x;
};

struct B {
    const struct A x;
};

int main() {
    struct B x = { .x = { .x = 1 } };

    assert( x.x.x == 1 );

    return 0;
}

struct A {
    int x;
    int y;
};

struct B {
    int x;
    struct A y;
};

int main() {
    struct B x = { .x = 1 };

    assert( x.x == 1 );

    assert( x.y.x == 0 );
    assert( x.y.y == 0 );

    return 0;
}

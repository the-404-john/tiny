struct A {
    int x;
    int y;
};

struct B {
    int x;
    struct A y;
};

int main() {
    struct B x = { .y.x = 1 };

    assert( x.x == 0 );

    assert( x.y.x == 1 );
    assert( x.y.y == 0 );

    return 0;
}

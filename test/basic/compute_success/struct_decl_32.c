struct A {
    int x;
    int y;
};

struct B {
    int x;
    struct A y;
};

int main() {
    struct A x = { .x = 1, .y = 2 };
    struct B y = { .y = x };

    assert( x.x == 1 );
    assert( x.y == 2 );

    assert( y.y.x == 1 );
    assert( y.y.y == 2 );

    y.y.x = 42;

    assert( x.x == 1 );
    assert( x.y == 2 );

    assert( y.y.x == 42 );
    assert( y.y.y == 2  );

    return 0;
}

struct A {
    int x;
};

struct B {
    struct A x;
};

int main() {
    struct A x = { .x = 1 };
    struct B y = { .x = x };

    assert( x.x == 1 );
    assert( y.x.x == 1 );

    return 0;
}

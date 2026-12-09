struct Tmp {
    int *x;
};

int foo( struct Tmp x ) {
    assert( *x.x == 0 );

    *x.x = 3;

    assert( *x.x == 3 );

    return 3;
}

int main() {
    int x = 0;
    struct Tmp y = { .x = &x };

    assert( y.x == &x );
    assert( *y.x == 0 );

    assert( foo( y ) == 3 );

    assert( y.x == &x );
    assert( *y.x == 3 );

    return 0;
}

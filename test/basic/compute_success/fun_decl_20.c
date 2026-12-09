struct Tmp {
    int x;
    int y;
};

int foo( struct Tmp *x ) {
    assert( x->x == 0 );
    assert( x->y == 1 );

    x->x = 2;
    x->y = 3;

    assert( x->x == 2 );
    assert( x->y == 3 );

    return 3;
}

int main() {
    struct Tmp x = { .x = 0, .y = 1 };

    assert( x.x == 0 );
    assert( x.y == 1 );

    assert( 3 == foo( &x ) );

    assert( x.x == 2 );
    assert( x.y == 3 );

    return 0;
}

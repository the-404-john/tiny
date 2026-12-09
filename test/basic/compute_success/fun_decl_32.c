union Tmp {
    int x;
    float y;
};

int foo( union Tmp *x ) {
    assert( x->x == 0 );
    x->x = 1;
    assert( x->x == 1 );

    return 3;
}

int main() {
    union Tmp x = { .x = 0 };

    assert( x.x == 0 );
    assert( 3 == foo( &x ) );
    assert( x.x == 1 );

    return 0;
}

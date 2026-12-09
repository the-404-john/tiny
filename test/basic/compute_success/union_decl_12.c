union Tmp {
    int x;
    union Tmp *y;
};

int foo( union Tmp x ) {
    assert( x.x == 0 );

    x.x = 2;

    assert( x.x == 2 );

    return 3;
}

int main() {
    union Tmp x = { .x = 0 };

    assert( 3 == foo( x ) );

    assert( x.x == 0 );

    return 0;
}

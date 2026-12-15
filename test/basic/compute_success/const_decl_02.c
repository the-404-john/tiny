struct Tmp {
    int x;
    int y;
};

int main() {
    const struct Tmp x = { .x = 1, .y = 2 };

    assert( x.x == 1 );
    assert( x.y == 2 );

    const struct Tmp y = x;

    assert( x.x == 1 );
    assert( x.y == 2 );

    assert( y.x == 1 );
    assert( y.y == 2 );

    struct Tmp z = x;

    assert( x.x == 1 );
    assert( x.y == 2 );

    assert( y.x == 1 );
    assert( y.y == 2 );

    assert( z.x == 1 );
    assert( z.y == 2 );

    z.x = 0;

    assert( x.x == 1 );
    assert( x.y == 2 );

    assert( y.x == 1 );
    assert( y.y == 2 );

    assert( z.x == 0 );
    assert( z.y == 2 );

    return 0;
}

struct Tmp {
    const int x;
};

int main() {
    struct Tmp x = { .x = 1 };

    assert( x.x == 1 );

    int y = x.x;

    assert( x.x == 1 );
    assert( y   == 1 );

    const int z = y;

    assert( x.x == 1 );
    assert( y   == 1 );
    assert( z   == 1 );

    y = 0;

    assert( x.x == 1 );
    assert( y   == 0 );
    assert( z   == 1 );

    return 0;
}

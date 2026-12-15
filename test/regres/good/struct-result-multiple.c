struct st
{
    int arr[30];
};

struct st mix(struct st a, struct st b)
{
    struct st s;
    for ( int i = 0; i < 30; ++i )
    {
        int x = i % 2 ? a.arr[ i / 2 ] + 1 : b.arr[ i / 2 ];
        s.arr[ i ] = x;
    }
    return s;
}

int main()
{
    struct st s = { { 0x10, 0x20, 0x30 } };

    struct st r = mix( mix( s, s ), mix( s, mix( s, s ) ) );

    assert( s.arr[ 0 ] == 0x10 );
    assert( s.arr[ 1 ] == 0x20 );
    assert( s.arr[ 2 ] == 0x30 );
    for ( int i = 3; i < 30; ++ i )
        assert( s.arr[ i ] == 0 );

    assert( r.arr[  0 ] == 0x10 );
    assert( r.arr[  1 ] == 0x11 );
    assert( r.arr[  2 ] == 0x11 );
    assert( r.arr[  3 ] == 0x12 );
    assert( r.arr[  4 ] == 0x11 );
    assert( r.arr[  5 ] == 0x21 );
    assert( r.arr[  6 ] == 0x21 );
    assert( r.arr[  7 ] == 0x22 );
    assert( r.arr[  8 ] == 0x20 );
    assert( r.arr[  9 ] == 0x31 );
    assert( r.arr[ 10 ] == 0x31 );
    assert( r.arr[ 11 ] == 0x32 );
    assert( r.arr[ 12 ] == 0x21 );
    assert( r.arr[ 13 ] == 0x01 );
    assert( r.arr[ 14 ] == 0x01 );
    assert( r.arr[ 15 ] == 0x02 );
    assert( r.arr[ 16 ] == 0x30 );
    assert( r.arr[ 17 ] == 0x01 );
    assert( r.arr[ 18 ] == 0x01 );
    assert( r.arr[ 19 ] == 0x02 );
    assert( r.arr[ 20 ] == 0x31 );
    assert( r.arr[ 21 ] == 0x01 );
    assert( r.arr[ 22 ] == 0x01 );
    assert( r.arr[ 23 ] == 0x02 );
    assert( r.arr[ 24 ] == 0x00 );
    assert( r.arr[ 25 ] == 0x01 );
    assert( r.arr[ 26 ] == 0x01 );
    assert( r.arr[ 27 ] == 0x02 );
    assert( r.arr[ 28 ] == 0x01 );
    assert( r.arr[ 29 ] == 0x01 );

    return 0;
}

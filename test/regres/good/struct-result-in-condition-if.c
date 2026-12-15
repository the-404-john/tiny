struct s
{
    int data[16];
};

struct s foo( int x )
{
    struct s res = { .data = { x } };
    return res;
}

int main()
{
    int x = 0;

    if ( foo( 1 ).data[ 1 ] )
        assert( false ); /* unreachable */

    x |= 0x01;

    if ( foo( 1 ).data[ 0 ] )
        x |= 0x02;

    x |= 0x04;

    if ( foo( 1 ).data[ 0 ] )
        x |= 0x08;
    else
        assert( false ); /* unreachable */

    x |= 0x10;

    if ( foo( 1 ).data[ 1 ] )
        assert( false ); /* unreachable */
    else
        x |= 0x20;

    x |= 0x40;

    assert( x == 0x7f );

    return 0;
}

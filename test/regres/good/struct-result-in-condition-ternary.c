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
    x |= foo( 1 ).data[ 0 ] ? 0x01 : 0x10;
    x |= foo( 1 ).data[ 1 ] ? 0x20 : 0x02;

    assert( x == 0x03 );

    return 0;
}

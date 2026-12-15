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
    int x = 42;

    for ( x = 1; foo( x ).data[ x - 1 ]; x++ )
        ;

    assert( x == 2 );

    return 0;
}

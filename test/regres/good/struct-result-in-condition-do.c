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

    do
    {
        ++x;
    }
    while ( foo( x ).data[ x - 1 ] );

    assert( x == 2 );

    return 0;
}

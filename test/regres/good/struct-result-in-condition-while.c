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

    while ( foo( x + 1 ).data[ x ] )
    {
        ++x;
    }

    assert( x == 1 );

    return 0;
}

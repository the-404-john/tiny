struct st
{
    int x;
    int y[3];
};

void foo(int a, struct st s, int b)
{
    int *pa = &a,
        *pb = &b;

    assert( a == 1 );
    assert( b == 2 );
    assert( *pa == 1 );
    assert( *pb == 2 );

    assert( s.x == 42 );
    assert( s.y[0] == 10 );
    assert( s.y[1] == 20 );
    assert( s.y[2] == 30 );

    a = 100;
    b = 200;
    *pa = 101;
    *pb = 201;

    s.x = 300;
    s.y[0] = 301;
    s.y[1] = 302;
    s.y[2] = 303;
}

int main()
{
    struct st s = { .x = 42, .y = { 10, 20, 30 } };

    foo( 1, s, 2 );

    assert( s.x == 42 );
    assert( s.y[0] == 10 );
    assert( s.y[1] == 20 );
    assert( s.y[2] == 30 );

    return 0;
}

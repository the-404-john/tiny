struct st
{
    int x;
    int y[3];
};

int foo(struct st s)
{
    struct st *p = &s;
    assert( p->x == 42 );
    assert( p->y[1] == 20 );

    p->y[2] = 5;
    assert( s.y[2] == 5 );

    return p->y[0];
}

int main()
{
    struct st s = { .x = 42, .y = { 10, 20, 30 } };
    int y0 = foo( s );
    assert( y0 == 10 );
    assert( s.y[2] == 30 );

    return 0;
}

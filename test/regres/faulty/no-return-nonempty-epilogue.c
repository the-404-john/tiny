struct st
{
    int x;
};

int bad( struct st s )
{
    struct st t = s;
    t.x -= 2;
    if ( s.x )
        return t.x + 2;
    s.x += 4;
}

int main()
{
    struct st s = { 0 };
    bad( s );
    return 0;
}

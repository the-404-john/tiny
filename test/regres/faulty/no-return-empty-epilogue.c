struct st
{
    int x;
};

int bad( struct st s )
{
}

int main()
{
    struct st s = { 0 };
    bad( s );
    return 0;
}

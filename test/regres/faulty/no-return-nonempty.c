int bad(bool b)
{
    int x;
    x = 2;
    if ( b )
        return x + 2;
    x += 4;
}

int main()
{
    bad( false );
    return 0;
}

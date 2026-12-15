int inc( int x ) { return 1 + x; }
int add( int a, int b ) { return a + b; }
int baz( bool b, int x )
{
    return add( 5, b ? inc( x ) : 2 );
}

int main()
{
    assert( baz( true, 10 ) == 16 );
    assert( baz( false, 10 ) == 7 );
    return 0;
}

struct num { int n; };

struct num inc( struct num x ) { ++x.n; return x; }
struct num add( struct num a, struct num b ) { a.n += b.n; return a; }
struct num baz( bool b, struct num x )
{
    struct num five = { 5 };
    return add( five, b ? inc( x ) : five );
}

int main()
{
    struct num ten = { 10 };
    assert( baz( true, ten ).n == 16 );
    assert( baz( false, ten ).n == 10 );
    return 0;
}

int main() {
    bool x = false;
    bool y = false;
    bool z = true;

    assert( !( x != false ) );
    assert( !( x != x     ) );

    assert( !( x != y ) );
    assert( !( y != x ) );

    assert( x != true );
    assert( true != x );

    assert( x != z );
    assert( z != x );

    return 0;
}

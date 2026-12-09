int main() {
    bool x = false;
    bool y = false;
    bool z = true;

    assert( x == false );
    assert( x == x );

    assert( x == y );
    assert( y == x );

    assert( !( x == z ) );

    return 0;
}

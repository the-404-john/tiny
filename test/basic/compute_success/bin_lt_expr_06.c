int main() {
    bool x = false;
    bool y = true;

    assert( x < y );
    assert( !( y < x ) );

    assert( !( y < y ) );
    assert( !( x < x ) );

    return 0;
}

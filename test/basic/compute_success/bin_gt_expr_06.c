int main() {
    bool x = false;
    bool y = true;

    assert( y > x );
    assert( !( x > y ) );

    assert( !( y > y ) );
    assert( !( x > x ) );

    return 0;
}

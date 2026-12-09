int main() {
    static int ( *x )( void );

    assert( x == nullptr );

    return 0;
}

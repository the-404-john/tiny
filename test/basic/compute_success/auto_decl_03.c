int main() {
    auto x = 1;

    assert( x == 1 );
    assert( _Generic( ( x ), typeof( int ): 1, default: 0 ) );

    return 0;
}

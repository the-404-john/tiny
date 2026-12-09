int main() {
    auto x = 1u;

    assert( x == 1u );
    assert( _Generic( ( x ), typeof( unsigned ): 1, default: 0 ) );

    return 0;
}

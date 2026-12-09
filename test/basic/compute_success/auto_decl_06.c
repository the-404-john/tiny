int main() {
    auto x = 1lu;

    assert( x == 1lu );
    assert( _Generic( ( x ), typeof( long unsigned ): 1, default: 0 ) );

    return 0;
}

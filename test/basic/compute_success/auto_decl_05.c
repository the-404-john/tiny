int main() {
    auto x = 1l;

    assert( x == 1l );
    assert( _Generic( ( x ), typeof( long ): 1, default: 0 ) );

    return 0;
}

int main() {
    auto x = true;

    assert( x == true );
    assert( _Generic( ( x ), typeof( bool ): 1, default: 0 ) );

    return 0;
}

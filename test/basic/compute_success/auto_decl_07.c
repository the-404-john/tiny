int main() {
    auto x = 1ll;

    assert( x == 1ll );
    assert( _Generic( ( x ), typeof( long long ): 1, default: 0 ) );

    return 0;
}

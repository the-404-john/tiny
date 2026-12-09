int main() {
    unsigned x = 0xf0f0'f0f0;
    unsigned y = 0xff00'ff00;
    unsigned z = 0x0f0f'0f0f;

    assert( ( x ^ y ) == ( y ^ x ) );
    assert( ( ( x ^ y ) ^ z ) == ( x ^ ( y ^ z ) ) );

    return 0;
}

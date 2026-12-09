int main() {
    assert( ( 0 ^ 0 ) == 0 );
    assert( ( 0 ^ 1 ) == 1 );
    assert( ( 1 ^ 0 ) == 1 );
    assert( ( 1 ^ 1 ) == 0 );

    assert( ( 0xf0f0 ^ 0x0ff0 ) == 0xff00 );

    return 0;
}

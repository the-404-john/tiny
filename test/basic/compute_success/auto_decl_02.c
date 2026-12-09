int main() {
    auto x = 'a';

    assert( x == 'a' );
    // Character constants have type int in C (unlike C++, where 'a' is
    // char) — that's why auto deduces int here, not char.
    //
    // This does NOT happen with bool: true/false are genuine bool-typed
    // keywords in C23 (6.4.5p13), so `auto b = true;` deduces bool,
    // not int.
    //
    // God, how much I hate C.
    assert( _Generic( ( x ), typeof( int ): 1, default: 0 ) );

    return 0;
}

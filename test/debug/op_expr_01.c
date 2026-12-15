int main() {
    int x = 0;
    int y = 0;

    assert( y == 0 );
    assert( x == 0 );

    y = x++;
    assert( x == 1 );
    assert( y == 0 );

    y = x--;
    assert( x == 0 );
    assert( y == 1 );

    y = --x;
    assert( x == -1 );
    assert( y == -1 );

    y = ++x;
    assert( x == 0 );
    assert( y == 0 );

    y = x += 2;
    assert( x == 2 );
    assert( y == 2 );

    y = x -= 1;
    assert( x == 1 );
    assert( y == 1 );

    y = x *= 2;
    assert( x == 2 );
    assert( y == 2 );

    y = x /= 2;
    assert( x == 1 );
    assert( y == 1 );

    y = x = 6;
    assert( x == 6 );
    assert( y == 6 );

    y = x %= 5;
    assert( x == 1 );
    assert( y == 1 );

    y = x <<= 1;
    assert( x == 2 );
    assert( y == 2 );

    y = x >>= 1;
    assert( x == 1 );
    assert( y == 1 );

    y = x = 0xff;
    assert( x == 0xff );
    assert( y == 0xff );

    y = x &= 0x0f;
    assert( x == 0x0f );
    assert( y == 0x0f );

    y = x |= 0xf0;
    assert( x == 0xff );
    assert( y == 0xff );

    y = x ^= 0x0f;
    assert( x == 0xf0 );
    assert( y == 0xf0 );

    return 0;
}

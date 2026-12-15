int foo( char a1, char a2, char a3, char a4, char a5, char a6, char a7,
         char a8, char a9, char a10, char a11, char a12 )
{
    return a12 | a9 | a8 | a7;
}

int main()
{
    unsigned x = 0xffffu;

    assert( 0x27 == foo( x, x, x, x, x, x, 0x1, 0x2, 0x4, 0x8, 0x10, 0x20 ) );
    assert( 0x27 == foo( x, x, x, x, x, x, 0x1, 0x2, 0x4, x, x, 0x20 ) );

    return 0;
}

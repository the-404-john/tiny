int main() {
    int  a = 0,
        *b = &a,
         c = 1;

    assert( a == 0 );
    assert( c == 1 );

    assert(  b == &a );
    assert( *b ==  0 );

    a = 1;

    assert(  b == &a );
    assert( *b ==  1 );

    return 0;
}

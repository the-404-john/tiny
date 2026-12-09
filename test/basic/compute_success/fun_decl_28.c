const static inline int foo( int x ) {
    return 3;
}

int main() {
    int x = foo( 0 );

    assert( 3 == x );
    assert( 3 == foo( 0 ) );

    return 0;
}

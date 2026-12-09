int cmp_int( const void *a, const void *b ) {
    assert( a != nullptr );
    assert( b != nullptr );

    const int *fst = ( const int * ) a;
    const int *snd = ( const int * ) b;

    return ( *fst > *snd ) - ( *fst < *snd );
}

int foo( const void *a,
         const void *b,
         int (*cmp)(const void *, const void * ) ) {
    assert( a != nullptr );
    assert( b != nullptr );

    assert( cmp != nullptr );

    assert( cmp( a, b ) ==  1 );
    assert( cmp( b, a ) == -1 );

    return 3;
}

int main() {
    int x = 1;
    int y = 0;

    assert(
        3
        ==
        foo(
            ( const void * ) &x,
            ( const void * ) &y,
            cmp_int
        )
    );

    return 0;
}

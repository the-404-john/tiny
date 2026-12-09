struct Tmp {
    int arr[ 2 ];
};

int foo( struct Tmp x ) {
    assert( x.arr[ 0 ] == 0 );
    assert( x.arr[ 1 ] == 0 );

    x.arr[ 0 ] = 2;

    assert( x.arr[ 0 ] == 2 );
    assert( x.arr[ 1 ] == 0 );

    return 3;
}

int main() {
    struct Tmp x = { };

    assert( x.arr[ 0 ] == 0 );
    assert( x.arr[ 1 ] == 0 );

    assert( foo( x ) == 3 );

    assert( x.arr[ 0 ] == 0 );
    assert( x.arr[ 1 ] == 0 );

    return 0;
}

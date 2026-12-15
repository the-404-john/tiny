int* foo() {
    static int arr[ 2 ];
    return arr;
}


int main() {
    int *fst = foo();

    assert( fst[ 0 ] == 0 );
    fst[ 0 ] = 1;
    assert( fst[ 0 ] == 1 );

    int *snd = foo();
    assert( snd[ 0 ] == 1 );

    assert( snd[ 1 ] == 0 );
    snd[ 1 ] = 2;
    assert( snd[ 1 ] == 2 );

    assert( fst[ 0 ] == 1 );
    assert( fst[ 1 ] == 2 );

    return 0;
}

struct Tmp {
    int arr[ 2 ];
};

int main() {
    struct Tmp x = { .arr = { [ 1 ] = 1, [ 0 ] = 0 } };

    assert( x.arr[ 0 ] == 0 );
    assert( x.arr[ 1 ] == 1 );

    return 0;
}

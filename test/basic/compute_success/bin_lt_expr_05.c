int main() {
    int arr[ 3 ];

    int *a = arr + 0;
    int *b = arr + 3;

    assert( a < b );
    assert( !( b < a ) );

    assert( !( b < b ) );
    assert( !( a < a ) );

    return 0;
}

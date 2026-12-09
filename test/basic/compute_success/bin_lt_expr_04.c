int main() {
    int arr[ 3 ];

    assert( arr + 0 < arr + 3 );
    assert( !( arr + 3 < arr + 0 ) );

    assert( !( arr + 3 < arr + 3 ) );
    assert( !( arr + 0 < arr + 0 ) );

    return 0;
}

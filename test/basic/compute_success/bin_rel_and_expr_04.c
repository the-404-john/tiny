int main() {
    enum { len = 3 };

    int idx = 4;
    int arr[ len ];

    assert( !( idx < len && arr[ idx ] == 0 ) );

    return 0;
}

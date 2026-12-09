int main() {
    int arr[ 1 ] = {};
    void *x = arr + 0;

    int y = ( int ) ( -1 )[ x ];

    return 0;
}

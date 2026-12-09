int main() {
    int arr[ 1 ] = {};
    void *x = arr + 0;

    int y = ( int ) x[ 0 ];

    return 0;
}

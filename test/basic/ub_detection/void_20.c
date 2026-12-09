int main() {
    int arr[ 1 ] = {};
    void *x = arr + 0;

    int y = ( int ) 0[ x ];

    return 0;
}

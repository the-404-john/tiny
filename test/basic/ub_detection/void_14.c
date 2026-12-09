int main() {
    int arr[ 2 ] = {};
    void *x = arr + 0;

    bool y = x <= ( arr + 1 );

    return 0;
}

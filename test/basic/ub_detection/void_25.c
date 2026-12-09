int main() {
    int arr[ 1 ] = {};
    void *x = arr + 0;

    x[ -1 ] = 0;

    return 0;
}

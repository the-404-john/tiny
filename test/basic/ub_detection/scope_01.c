int main() {
    int *ptr = nullptr;

    if ( true )
        ptr = ( int[] ){ 1 };

    int x = *ptr - 1; // Error

    return 0;
}

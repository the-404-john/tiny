int main() {
    for ( int i = 1; i <= 4; ++i ) {
        typedef int X[ i ];

        X x = {};
    }

    return 0;
}

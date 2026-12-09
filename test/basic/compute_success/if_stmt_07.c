int main() {
    int x = 0;

    if ( false ) {
        x = 1;
    } else if ( false ) {
        x = 2;
    } else {
        x = 3;
    }

    assert( x == 3 );

    return 0;
}

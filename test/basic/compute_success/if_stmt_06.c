int main() {
    int x = 0;

    if ( false ) {
        x = 1;
    } else if ( true ) {
        x = 2;
    } else {
        x = 3;
    }

    assert( x == 2 );

    return 0;
}

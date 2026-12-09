int main() {
    int x = 0;

    if ( true ) {
        x = 1;
    } else if ( true ) {
        x = 2;
    } else {
        x = 3;
    }

    assert( x == 1 );

    return 0;
}

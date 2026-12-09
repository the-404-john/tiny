int main() {
    int x = 0;

    if ( true ) {
        if ( false )
            x = 1;
            x = 2;
    }

    assert( x == 2 );

    return 0;
}

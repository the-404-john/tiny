int main() {
    int x = 0;
    int y = 0;

    while ( y < 4 ) {
        y += 1;

        if ( y == 2 )
            continue;

        x += 1;
    }

    assert( x == 3 );
    assert( y == 4 );

    return 0;
}

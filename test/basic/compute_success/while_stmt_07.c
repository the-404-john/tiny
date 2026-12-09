int main() {
    int x = 0;

    while ( x < 4 ) {
        if ( x == 2 )
            break;

        x += 1;
    }

    assert( x == 2 );

    return 0;
}

int main() {
    int x = 0;

    while ( true ) {
        if ( x == 4 )
            break;

        x += 1;
    }

    assert( x == 4 );

    return 0;
}

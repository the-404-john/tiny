int main() {
    int x = 0;

    do {
        if ( x == 2 )
            break;

        x += 1;
    } while ( x < 4 );

    assert( x == 2 );

    return 0;
}

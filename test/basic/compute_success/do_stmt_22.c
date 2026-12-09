int main() {
    int x = 1;

    do {
        if ( x == 2 )
            break;

        x += 1;
    } while ( x );

    assert( x == 2 );

    return 0;
}

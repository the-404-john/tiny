int main() {
    int x = 0;

    do {
        if ( x == 1 )
            break;

        x += 1;
    } while ( 0, 1 );

    assert( x == 1 );

    return 0;
}

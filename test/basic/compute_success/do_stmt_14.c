int main() {
    int x = 0;

    do {
        if ( x == 4 )
            break;

        x += 1;
    } while ( true );

    assert( x == 4 );

    return 0;
}


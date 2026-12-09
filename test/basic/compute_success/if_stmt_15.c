int main() {
    int x = 0;

    if ( true )
        if ( false )
            x = 1;

    assert( x == 0 );

    return 0;
}

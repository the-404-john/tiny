int foo() {
    return 3;
}

int main() {
    int x = 0;
    int y = 0;

    do {
        if ( y == 1 )
            break;

        y += 1;
    } while ( ( x = foo() ) );

    assert( x == 3 );
    assert( y == 1 );

    return 0;
}

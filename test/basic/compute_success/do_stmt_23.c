int foo() {
    return 3;
}

int main() {
    int x = 0;

    do {
        if ( x == 1 )
            break;

        x += 1;
    } while ( foo() );

    assert( x == 1 );

    return 0;
}

int foo() {
    return 3;
}

int bar( int *ptr ) {
    return ( *ptr = foo(), 0 );
}

int main() {
    int x = 0;

    assert( bar( &x ) == 0 );
    assert( x == 3 );

    return 0;
}

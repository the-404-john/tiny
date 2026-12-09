int ( *x[ 1 ][ 1 ][ 1 ] [ 1 ][ 1 ][ 1 ] [ 1 ][ 1 ][ 1 ] [ 1 ] )( void );

int foo() {
    return 3;
}

int main() {
    x[ 0 ][ 0 ][ 0 ] [ 0 ][ 0 ][ 0 ] [ 0 ][ 0 ][ 0 ] [ 0 ] = &foo;

    return 0;
}

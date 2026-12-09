int foo( int x, int y ) {
    return 3;
}

int main() {
    int ( *x )( int, int ) = foo;

    ( **x )( 0, 1 );

    return 0;
}

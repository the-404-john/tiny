int foo( int, int ) {
    return 3;
}

int main() {
    int ( *x )( int x, int y ) = foo;

    x( 0, 1 );

    return 0;
}

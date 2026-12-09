int foo( int x ) {
    return 3;
}

int ( *get_fn( void ) )( int ) {
    return foo;
}

int main() {
    int ( *x )( int ) = get_fn();

    x( 0 );

    return 0;
}

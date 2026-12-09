int foo( int a, float b ) {
    return 3;
}

int main() {
    int ( *x )( int a, float b ) = foo;

    assert( x == foo );

    return 0;
}

int foo() {
    return 3;
}

int main() {
    int ( *x )( void ) = foo;

    assert( x == foo );

    return 0;
}

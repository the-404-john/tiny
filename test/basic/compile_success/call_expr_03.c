int foo( void ) {
    return 3;
}

int main() {
    int ( *x )( void ) = foo;

    x();

    return 0;
}

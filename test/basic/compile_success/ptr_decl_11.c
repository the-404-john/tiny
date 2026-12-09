int foo() {
    return 3;
}

int main() {
    int ( *x )( void ) = foo;

    return 0;
}

int foo( int a, float b ) {
    return 3;
}

int main() {
    int ( *x )( int, float ) = foo;

    return 0;
}

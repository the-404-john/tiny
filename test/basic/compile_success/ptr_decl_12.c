int foo( int a, float b ) {
    return 3;
}

int main() {
    int ( *x )( int a , float b ) = foo;

    return 0;
}

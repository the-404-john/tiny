int foo( int x, int y ) {
    return 3;
}

int main() {
    int ( *z )( int x, int y ) = foo; // Error

    return 0;
}

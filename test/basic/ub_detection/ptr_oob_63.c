int foo( int x[] ) {
    x -= 1;

    return 3;
}

int main() {
    int x;

    foo( &x );

    return 0;
}

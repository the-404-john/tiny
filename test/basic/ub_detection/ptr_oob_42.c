int foo( int *x ) {
    return 3;
}

int main() {
    int x;

    foo( &x + 2 );

    return 0;
}

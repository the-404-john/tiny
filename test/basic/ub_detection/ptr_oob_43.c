int foo( int *x ) {
    return 3;
}

int main() {
    int x;

    foo( &x - 1 );

    return 0;
}

int main() {
    int x = 0;
    int *y = &x;

    assert( *y == 0 );

    *y = 1;

    assert( *y == 1 );
    assert(  x == 1 );

    return 0;
}

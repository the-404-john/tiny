int main() {
    int x = 0;
    int *y = &x;
    int **z = &y;

    assert( y == &x );
    assert( z == &y );

    return 0;
}

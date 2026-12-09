int main() {
    int x = 0;
    const int *y = &x;

    assert( *y == 0 );

    return 0;
}

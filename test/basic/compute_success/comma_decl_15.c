int main() {
    volatile int x = 0,
                 y = 1;

    assert( x == 0 );
    assert( y == 1 );

    return 0;
}

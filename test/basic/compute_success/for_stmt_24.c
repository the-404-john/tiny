int main() {
    int x = 0;

    for ( ; &x; ) {
        x += 1;
        break;
    }

    assert( x == 1 );

    return 0;
}

int main() {
    int x = 0;

    for ( ; false ; ) {
        x += 1;
        break;
    }

    assert( x == 0 );

    return 0;
}

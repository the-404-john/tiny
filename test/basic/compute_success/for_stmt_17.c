int main() {
    int x = 0;

    for ( x = 1;; ) {
        x += 1;
        break;
    }

    assert( x == 2 );

    return 0;
}

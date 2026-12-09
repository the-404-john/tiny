int main() {
    int x = 0;

    for ( ; true ; ) {
        x += 1;
        break;
    }

    assert( x == 1 );

    return 0;
}

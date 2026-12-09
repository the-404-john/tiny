int main() {
    int x = 0;

    for ( ; nullptr; ) {
        x += 1;
        break;
    }

    assert( x == 0 );

    return 0;
}

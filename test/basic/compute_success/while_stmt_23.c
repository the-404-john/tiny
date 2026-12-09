int main() {
    int x = 0;

    while ( x ) {
        x += 1;
        break;
    }

    assert( x == 0 );

    return 0;
}

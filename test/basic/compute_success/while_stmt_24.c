int main() {
    int x = 1;

    while ( x ) {
        x += 1;
        break;
    }

    assert( x == 2 );

    return 0;
}

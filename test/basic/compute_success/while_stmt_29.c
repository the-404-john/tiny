int main() {
    int x = 0;

    while ( 'a' ) {
        x += 1;
        break;
    }

    assert( x == 1 );

    return 0;
}

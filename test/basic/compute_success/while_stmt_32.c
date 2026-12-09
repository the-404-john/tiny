int main() {
    int x = 0;

    while ( 0 ? 1 : 0 ) {
        x += 1;
        break;
    }

    assert( x == 0 );

    return 0;
}

int main() {
    int x = 0;

    while ( 42 ) {
        x += 1;
        break;
    }

    assert( x == 1 );

    return 0;
}

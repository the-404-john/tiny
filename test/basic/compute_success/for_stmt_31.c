int main() {
    int x = 0;

    for ( ; 'a'; ) {
        x += 1;
        break;
    }

    assert( x == 1 );

    return 0;
}

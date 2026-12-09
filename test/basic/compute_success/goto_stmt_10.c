int main() {
    int x = 0;

    while ( true ) {
        while ( true ) {
            x += 1;
            goto out;
        }
    }

out:
    assert( x == 1 );

    return 0;
}

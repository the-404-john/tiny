int main() {
    int x = 0;

    goto out;

    for ( ; x < 10; ) {
out:
        x += 2;
    }

    assert( x == 10 );

    return 0;
}

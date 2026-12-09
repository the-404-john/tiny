int main() {
    int x = 0;

loop:
    if ( x == 5 )
        goto out;

    x += 1;
    goto loop;

out:
    assert( x == 5 );

    return 0;
}

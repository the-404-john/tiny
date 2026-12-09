int main() {
    int x = 0;

    if ( true ) {
        if ( x == 0 )
            goto out;

        return 1;

    } else {
out:
        return 0;
    }
}

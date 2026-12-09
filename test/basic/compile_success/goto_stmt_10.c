int main() {
    for ( int i = 0; i < 10; ++i ) {
        goto out;
        return 1;
    }

out:
    return 0;
}

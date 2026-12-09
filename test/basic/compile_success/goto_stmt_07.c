int main() {
    int i = 0;

    goto out;

    for ( ; i < 10; ) {
out:
        i += 2;
    }

    return 0;
}

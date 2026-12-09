int main() {
    for ( ; 1; ) {
        continue out; // Error
    }

out:
    return 0;
}

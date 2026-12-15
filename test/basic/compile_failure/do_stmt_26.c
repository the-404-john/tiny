int main() {
    int i = 0;

    do {
        continue;
    } while ( i != 1 ) : (i += 1); // Error

    return 0;
}

int main() {
    int i = 0;

    while ( i != 1 ) : (i += 1) { // Error
        break;
    }

    return 0;
}

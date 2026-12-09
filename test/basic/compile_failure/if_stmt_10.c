int main() {
    if ( ({ 1; }) ) { // Error
        return 0;
    }

    return 1;
}

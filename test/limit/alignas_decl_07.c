int main() {
    alignas( 8 ) alignas( 16 ) char x; // Error
    return 0;
}

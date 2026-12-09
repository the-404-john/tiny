int main() {
    alignas( 16 ) struct { int x; int y; } z; // Error
    return 0;
}

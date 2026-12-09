int main() {
    alignas( 16 ) struct { int x; int y; } x;

    return 0;
}

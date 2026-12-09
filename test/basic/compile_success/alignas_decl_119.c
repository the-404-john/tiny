int main() {
    alignas( struct { int x; int y; } ) char x;

    return 0;
}

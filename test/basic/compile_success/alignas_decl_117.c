int main() {
    alignas( struct Tmp { int x; int y; } ) char x;

    return 0;
}

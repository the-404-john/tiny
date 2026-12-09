int main() {
    alignas( 16 ) struct Tmp { int x; int y; } x;

    return 0;
}

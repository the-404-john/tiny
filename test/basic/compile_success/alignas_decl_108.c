int main() {
    alignas( 16 ) union Tmp { int x; float y; } x;

    return 0;
}

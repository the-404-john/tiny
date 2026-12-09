int main() {
    alignas( union Tmp { int x; float y; } ) char x;

    return 0;
}

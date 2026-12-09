int main() {
    alignas( union { int x; float y; } ) char x;

    return 0;
}

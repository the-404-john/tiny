int main() {
    alignas( 16 ) union { int x; float y; } x;

    return 0;
}

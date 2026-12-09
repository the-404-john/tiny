int main() {
    alignas( 16 ) struct { unsigned x: 3; unsigned y: 1; } x;

    return 0;
}

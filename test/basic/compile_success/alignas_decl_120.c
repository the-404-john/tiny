int main() {
    alignas( struct { unsigned x: 3; unsigned y: 1; } ) char x;

    return 0;
}

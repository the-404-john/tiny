int main() {
    alignas( struct Tmp { unsigned x: 3; unsigned y: 1; } ) char x;

    return 0;
}

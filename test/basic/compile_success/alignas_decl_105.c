int main() {
    alignas( 16 ) struct Tmp { unsigned x: 3; unsigned y: 1; } x;

    return 0;
}

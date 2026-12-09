int main() {
    alignas( enum Tmp : unsigned { X, Y, Z } ) char x;

    return 0;
}

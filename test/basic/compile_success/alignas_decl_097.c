int main() {
    alignas( 16 ) enum Tmp : unsigned { X, Y, Z } x;

    return 0;
}

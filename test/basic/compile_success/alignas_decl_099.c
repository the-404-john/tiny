int main() {
    alignas( 16 ) enum : unsigned { X, Y, Z } x;

    return 0;
}

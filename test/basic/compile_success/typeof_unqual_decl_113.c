int main() {
    enum : unsigned { X, Y, Z } x;

    typeof_unqual( x ) y;

    return 0;
}

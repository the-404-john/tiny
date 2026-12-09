int main() {
    struct Tmp { int x; int y; } x;

    typeof_unqual( x ) y;

    return 0;
}

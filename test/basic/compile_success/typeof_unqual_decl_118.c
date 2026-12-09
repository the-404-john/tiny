int main() {
    union { int x; float y; } x;

    typeof_unqual( x ) y;

    return 0;
}

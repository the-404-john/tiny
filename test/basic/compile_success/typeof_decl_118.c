int main() {
    union { int x; float y; } x;

    typeof( x ) y;

    return 0;
}

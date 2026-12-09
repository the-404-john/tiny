int main() {
    alignas( 16 ) struct Tmp { int x; int y; } z; // Error
    return 0;
}

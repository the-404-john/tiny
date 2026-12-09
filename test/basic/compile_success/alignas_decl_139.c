int main() {
    static volatile alignas( 16 ) const int x;

    return 0;
}

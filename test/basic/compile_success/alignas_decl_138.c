int main() {
    static volatile const alignas( 16 ) int x;

    return 0;
}

int main() {
    static alignas( 16 ) volatile const int x;

    return 0;
}

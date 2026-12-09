int main() {
    alignas( 16 ) static volatile const int x;

    return 0;
}

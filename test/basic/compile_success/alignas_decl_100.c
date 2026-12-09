struct Tmp {
    int x;
    int y;
};

int main() {
    alignas( 16 ) struct Tmp x;

    return 0;
}

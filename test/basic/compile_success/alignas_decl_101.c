struct Tmp {
    unsigned x: 3;
    unsigned y: 1;
};

int main() {
    alignas( 16 ) struct Tmp x;

    return 0;
}

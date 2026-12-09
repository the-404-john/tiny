enum Tmp : unsigned {
    X,
    Y,
    Z
};

int main() {
    alignas( 16 ) enum Tmp x;

    return 0;
}

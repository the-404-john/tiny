enum Tmp : unsigned {
    X,
    Y,
    Z
};

int main() {
    alignas( enum Tmp ) char x;

    return 0;
}

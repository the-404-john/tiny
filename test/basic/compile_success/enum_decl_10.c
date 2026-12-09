enum Tmp {
    X = 1,
    Y,
    Z
};

int main() {
    enum { X = 2 };

    enum Tmp x = X;

    return 0;
}

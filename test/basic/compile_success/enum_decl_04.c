enum Tmp {
    X = 1,
    Y = X,
    Z = X
};

int main() {
    enum Tmp x = X;

    return 0;
}

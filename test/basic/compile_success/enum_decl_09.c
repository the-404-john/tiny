enum Tmp {
    X = 2,
    Y,
    Z
};

int main() {
    enum Tmp {
        X = 1,
        Y,
        Z
    };

    enum Tmp x = X;

    return 0;
}

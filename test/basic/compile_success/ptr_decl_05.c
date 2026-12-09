enum Tmp {
    X,
    Y,
    Z
};

int main() {
    enum Tmp x;
    enum Tmp *y = &x;

    return 0;
}

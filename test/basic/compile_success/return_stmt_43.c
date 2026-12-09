enum Tmp {
    X,
    Y,
    Z
};

enum Tmp foo() {
    return X;
}

int main() {
    foo();

    return 0;
}

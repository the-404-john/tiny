enum Tmp {
    X,
    Y,
    Z
};

enum Tmp foo() {
    return X;
}

int main() {
    assert( foo() == X );

    return 0;
}

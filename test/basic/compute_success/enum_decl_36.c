enum Tmp {
    X = 1
};

enum Tmp foo() {
    return X;
}

int main() {
    struct Tmp {
        int x;
    };

    assert( foo() == X );

    return 0;
}

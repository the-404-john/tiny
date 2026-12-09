enum Tmp {
    X,
    Y,
    Z
};

int main() {
    typedef enum Tmp X;

    X x = Y;

    return 0;
}

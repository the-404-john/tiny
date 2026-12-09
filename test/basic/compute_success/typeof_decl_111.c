enum Tmp : unsigned {
    X,
    Y,
    Z
};

int main() {
    enum Tmp x;

    typeof( x ) y;

    return 0;
}

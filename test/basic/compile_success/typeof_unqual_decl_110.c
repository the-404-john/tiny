enum Tmp : unsigned {
    X,
    Y,
    Z
};

int main() {
    enum Tmp x;

    typeof_unqual( x ) y;

    return 0;
}

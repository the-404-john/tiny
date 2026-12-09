enum Tmp : unsigned {
    X,
    Y,
    Z
};

int main() {
    typeof_unqual( enum Tmp ) x;

    return 0;
}

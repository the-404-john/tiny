enum Tmp {
    X = 0,
    Y,
    Z
};

int main() {
    static enum Tmp x;

    assert( x == 0 );
    assert( x == X );

    return 0;
}

enum Tmp {
    X = 0,
    Y = 1
};

int main() {
    static_assert( X != Y );

    return 0;
}

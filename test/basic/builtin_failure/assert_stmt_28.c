int main() {
    struct Tmp {
        int x;
        int y;
    };

    struct Tmp x = {};

    assert( x ); // Error

    return 0;
}

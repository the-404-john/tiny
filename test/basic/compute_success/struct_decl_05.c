int main() {
    struct Tmp {
        int x;
        int y;
    };

    struct Tmp x = { 0, 1 };

    assert( x.x == 0 );
    assert( x.y == 1 );

    return 0;
}

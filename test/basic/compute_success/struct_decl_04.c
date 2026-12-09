int main() {
    struct Tmp {
        int x;
        int y;
    };

    struct Tmp x = { 0 };

    assert( x.x == 0 );
    assert( x.y == 0 );

    return 0;
}

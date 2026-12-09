struct Tmp {
    int x, y;
};

int main() {
    struct Tmp x = { };

    assert( x.x == 0 );
    assert( x.y == 0 );

    return 0;
}

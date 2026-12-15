struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp x = { .x = 1 };

    assert( x.x == 1 );
    assert( x.y == 0 );

    return 0;
}

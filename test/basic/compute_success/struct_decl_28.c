struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp x = { .y = 1 };

    assert( x.x == 0 );
    assert( x.y == 1 );

    return 0;
}

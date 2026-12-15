struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp x = { .x = 0, .y = 1, .x = 2 };

    assert( x.x == 2 );
    assert( x.y == 1 );

    return 0;
}

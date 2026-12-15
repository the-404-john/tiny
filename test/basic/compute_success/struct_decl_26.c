struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp x = { .x = 0, .y = 1, .y = 2 };

    assert( x.x == 0 );
    assert( x.y == 2 );

    return 0;
}

int main() {
    struct Tmp {
        int x;
        int y;
    } x = { .x = 0, .y = 1 };

    assert( x.x == 0 );
    assert( x.y == 1 );

    return 0;
}

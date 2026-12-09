struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp x = { .x = 0, .y = 1 };
    struct Tmp *y = &x;

    assert( y->x == 0 );
    assert( y->y == 1 );

    return 0;
}

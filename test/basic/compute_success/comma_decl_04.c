struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp x = { .x = 0, .y = 1 },
               y = { .x = 2, .y = 3 };

    assert( x.x == 0 );
    assert( x.y == 1 );

    assert( y.x == 2 );
    assert( y.y == 3 );

    return 0;
}

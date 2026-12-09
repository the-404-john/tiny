struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp x = { },
               y = { .x = 2, .y = 3 };

    assert( x.x == 0 );
    assert( x.y == 0 );

    assert( y.x == 2 );
    assert( y.y == 3 );

    return 0;
}

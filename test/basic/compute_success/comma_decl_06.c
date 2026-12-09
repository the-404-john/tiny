union Tmp {
    int x;
    union Tmp *y;
};

int main() {
    union Tmp x = { .x = 0 },
              y = { .y = &x };

    assert( x.x == 0 );

    assert( y.y == &x );
    assert( y.y->x ==  0 );

    x.x = 1;

    assert( y.y == &x );
    assert( y.y->x ==  1 );

    return 0;
}

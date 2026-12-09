struct Tmp {
    int x, y, z;
};

int main() {
    struct Tmp x = { .x = 0, .y = 1, .z = 2 };

    assert( x.x == 0 );
    assert( x.y == 1 );
    assert( x.z == 2 );

    return 0;
}

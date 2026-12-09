int main() {
    struct Tmp {
        int x_1;
        struct {
            int y;
            int z;
        } x_2;
    };

    struct Tmp x = { .x_1 = 0, .x_2.y = 1, .x_2.z = 2 };

    assert( x.x_1 == 0 );
    assert( x.x_2.y == 1 );
    assert( x.x_2.z == 2 );

    return 0;
}

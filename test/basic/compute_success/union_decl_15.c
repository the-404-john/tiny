union Tmp {
    int x, y, z;
};

int main() {
    union Tmp x = { .x = 1 };

    assert( x.x == 1 );
    assert( x.y == 1 );
    assert( x.z == 1 );

    return 0;
}

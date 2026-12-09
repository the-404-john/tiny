union Tmp {
    int x;
    float y;
};

int main() {
    const union Tmp x = { .x = 0 };

    assert( x.x == 0 );

    return 0;
}

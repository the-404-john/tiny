int main() {
    union Tmp {
        int x;
        union Tmp *y;
    };

    union Tmp x = { };

    assert( x.x == 0 );

    return 0;
}

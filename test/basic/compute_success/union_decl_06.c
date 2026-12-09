union Tmp {
    int x;
    float y;
};

int main() {
    union Tmp {
        int x;
        union Tmp *y;
    };

    union Tmp x = { .x = 0 };

    assert( x.x == 0 );

    return 0;
}

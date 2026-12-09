union Tmp {
    int x;
    union Tmp *y;
};

int main() {
    union Tmp x = { .x = 0 };
    union Tmp *y = &x;

    assert( y->x == 0 );

    return 0;
}

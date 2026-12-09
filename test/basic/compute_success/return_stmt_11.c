union Tmp {
    int x;
    float y;
};

union Tmp foo() {
    union Tmp x = { .x = 0 };

    return x;
}

int main() {
    union Tmp x = foo();

    assert( x.x == 0 );

    return 0;
}

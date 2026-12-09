union Tmp {
    int x;
    float y;
};

union Tmp foo() {
    return ( union Tmp ){ .x = 0 };
}

int main() {
    union Tmp x = foo();

    assert( x.x == 0 );

    return 0;
}

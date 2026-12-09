struct Tmp {
    int x;
    int y;
};

struct Tmp foo() {
    struct Tmp x = { .x = 0, .y = 1 };

    return x;
}

int main() {
    struct Tmp x = foo();

    assert( x.x == 0 );
    assert( x.y == 1 );

    return 0;
}

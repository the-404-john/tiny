struct Tmp {
    int x;
    int y;
};

struct Tmp foo() {
    return ( struct Tmp ){ .x = 0, .y = 1 };
}

int main() {
    struct Tmp x = foo();

    assert( x.x == 0 );
    assert( x.y == 1 );

    assert( 0 == foo().x );
    assert( 1 == foo().y );

    return 0;
}

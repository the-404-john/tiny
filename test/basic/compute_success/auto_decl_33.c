int foo() {
    return 3;
}

int main() {
    auto x = foo();

    assert( x == 3 );

    assert(
        _Generic( ( x ),
            typeof( int ): 1,
            default: 0
        )
    );

    return 0;
}

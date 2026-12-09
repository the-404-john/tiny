int foo() {
    return 0;
}

int main() {
    auto x = foo;

    assert( x == foo );

    assert(
        _Generic( ( x ),
            typeof( int ( * )( void ) ): 1,
            default: 0
        )
    );

    return 0;
}

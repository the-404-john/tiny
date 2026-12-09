int foo() {
    return 3;
}

int bar() {
    return 0;
}

int main() {
    assert( 3 == foo() );
    assert( 0 == bar() );

    assert( 3 == foo() );
    assert( 0 == bar() );

    assert( 3 == foo() );
    assert( 0 == bar() );

    assert( 3 == foo() );
    assert( 3 == foo() );
    assert( 3 == foo() );

    assert( 0 == bar() );
    assert( 0 == bar() );
    assert( 0 == bar() );

    return 0;
}

int x;

bool foo() {
    x += 1;

    return true;
}

bool bar() {
    x += 1;

    return false;
}

int main() {
    x = 0;
    assert( ( bar() && bar() ) == false );
    assert( x == 1 );

    x = 0;
    assert( ( bar() && foo() ) == false );
    assert( x == 1 );

    x = 0;
    assert( ( foo() && bar() ) == false );
    assert( x == 2 );

    x = 0;
    assert( ( foo() && foo() ) == true );
    assert( x == 2 );

    x = 0;
    assert( ( true && foo() ) == true );
    assert( x == 1 );

    x = 0;
    assert( ( false && foo() ) == false );
    assert( x == 0 );

    x = 0;
    assert( ( true && bar() ) == false );
    assert( x == 1 );

    x = 0;
    assert( ( false && bar() ) == false );
    assert( x == 0 );

    x = 0;
    assert( ( foo() && true ) == true );
    assert( x == 1 );

    x = 0;
    assert( ( foo() && false ) == false );
    assert( x == 1 );

    x = 0;
    assert( ( bar() && true ) == false );
    assert( x == 1 );

    x = 0;
    assert( ( bar() && false ) == false );
    assert( x == 1 );

    return 0;
}

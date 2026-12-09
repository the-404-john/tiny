int foo() {
    return 3;
}

int main() {
    int x = 0;
    int y = 0;

    if ( ( x = foo() ) )
        y = 1;

    assert( x == 3 );
    assert( y == 1 );

    return 0;
}

int foo() {
    return 3;
}

int main() {
    int x = 0;
    int y = 0;

    for ( ; ( x = foo() ); ) {
        y += 1;
        break;
    }

    assert( x == 3 );
    assert( y == 1 );

    return 0;
}

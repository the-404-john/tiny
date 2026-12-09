int foo( int *ptr ) {
    ptr += 1;

    return 3;
}

int main() {
    int x = 0;
    int *ptr = &x;

    assert( ptr == &x );
    assert( 3 == foo( ptr ) );
    assert( ptr == &x );

    return 0;
}

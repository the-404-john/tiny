int foo( int *ptr ) {
    assert( ptr == nullptr );
    return 3;
}

int main() {
    assert( 3 == foo( nullptr ) );

    return 0;
}

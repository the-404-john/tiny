int* foo( int *ptr ) {
    return ptr;
}

int main() {
    int x;
    assert( foo( &x ) == &x );

    return 0;
}

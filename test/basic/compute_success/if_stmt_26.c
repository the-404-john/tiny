int foo() {
    return 0;
}

int main() {
    int x = 0;

    if ( foo() )
        x = 1;

    assert( x == 0 );

    return 0;
}

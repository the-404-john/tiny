int foo() {
    return 3;
}

int main() {
    int x = 0;

    if ( foo() )
        x = 1;

    assert( x == 1 );

    return 0;
}

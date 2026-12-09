int foo() {
    return 3;
}

int bar() {
    return 0;
}

int main() {
    int x = foo(),
        y = bar();

    assert( x == 3 );
    assert( y == 0 );

    return 0;
}

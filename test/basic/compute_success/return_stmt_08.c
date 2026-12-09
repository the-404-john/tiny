int foo() {
    return 3;
}

int bar() {
    return foo();
}

int main() {
    assert( bar() == 3 );

    return 0;
}

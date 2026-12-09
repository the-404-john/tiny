int foo() {
    int x = 2;
    return ++x;
}

int main() {
    assert( foo() == 3 );

    return 0;
}

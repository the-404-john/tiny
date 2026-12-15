int foo() {
    static int x = 0;
    return x++;
}


int main() {
    assert( foo() == 0 );
    assert( foo() == 1 );
    assert( foo() == 2 );

    return 0;
}

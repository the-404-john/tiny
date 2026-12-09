int foo() {
    int x = 0;
    return x += 3;
}

int main() {
    assert( foo() == 3 );

    return 0;
}

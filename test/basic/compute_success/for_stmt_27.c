int foo() {
    return 3;
}

int main() {
    int x = 0;

    for ( ; foo(); ) {
        x += 1;
        break;
    }

    assert( x == 1 );

    return 0;
}

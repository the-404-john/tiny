int foo() {
    return 3;
}

int main() {
    int x = 0;

    switch ( foo() ) {
        case 0:
            x = 1;
            break;

        case 1:
            x = 2;
            break;

        default:
            x = 3;
            break;
    }

    assert( x == 3 );

    return 0;
}

int foo() {
    return 3;
}

int main() {
    int x = 0;

    switch ( foo() ) {
        case 0:
            x = 1;
            break;

        case 3:
            x = 2;
            break;

        default:
            x = 3;
            break;
    }

    assert( x == 2 );

    return 0;
}

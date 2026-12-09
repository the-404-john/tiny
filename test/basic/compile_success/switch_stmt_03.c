int foo() {
    return 3;
}

int main() {
    switch ( foo() ) {
        case 0:
            int x = 1;
            break;

        case 1:
            int y = 2;
            break;

        default:
            int z = 3;
            break;
    }

    return 0;
}

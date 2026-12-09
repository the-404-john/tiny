int foo() {
    return 3;
}

int main() {
    do {
        int x = 0;
    } while ( foo() != 3 );

    return 0;
}

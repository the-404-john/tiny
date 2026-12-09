int foo() {
    return 3;
}

int main() {
    for ( int i = 0; foo() != 3; ++i ) {
        int x = 0;
    }

    return 0;
}

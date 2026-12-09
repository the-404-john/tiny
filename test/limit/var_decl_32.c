int foo() {
    return 3;
}

int bar( int x[ foo() ] ) { // Error
    return 3;
}

int main() {
    return 0;
}

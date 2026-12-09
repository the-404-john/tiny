void foo() {
    break; // Error
}

int main() {
    for ( ; 1 ; ) {
        foo();
    }

    return 0;
}

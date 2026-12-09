void foo() {
    continue; // Error
}

int main() {
    for ( ; 1 ; ) {
        foo();
    }

    return 0;
}

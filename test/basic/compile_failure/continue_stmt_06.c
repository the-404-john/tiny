void foo() {
    continue; // Error
}

int main() {
    while ( 1 ) {
        foo();
    }

    return 0;
}

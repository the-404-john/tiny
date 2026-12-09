void foo() {
    break; // Error
}

int main() {
    while ( 1 ) {
        foo();
    }

    return 0;
}

void foo() {
    continue; // Error
}

int main() {
    do {
        foo();
    } while ( 1 );

    return 0;
}


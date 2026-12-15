void foo() {
}

int main() {
    do {
        continue;
    } while ( foo() ); // Error

    return 0;
}

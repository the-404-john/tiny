int foo() {
    return 3;
}

int main() {
    typeof_unqual( foo() ) x; // Error

    return 0;
}

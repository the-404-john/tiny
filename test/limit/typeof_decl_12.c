int foo() {
    return 3;
}

int main() {
    typeof( foo() ) x; // Error
    return 0;
}

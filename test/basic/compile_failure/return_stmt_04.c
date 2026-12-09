int foo() {
    return 3;
}

void bar() {
    return foo(); // Error
}

int main() {
    return 0;
}

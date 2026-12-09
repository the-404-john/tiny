int foo() {
    return 3;
}

int bar() {
    return foo();
}

int main() {
    bar();

    return 0;
}

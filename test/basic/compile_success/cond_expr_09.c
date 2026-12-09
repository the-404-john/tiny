int foo() {
    return 3;
}

int bar() {
    return 3;
}

int main() {
    true ? foo : bar;

    return 0;
}

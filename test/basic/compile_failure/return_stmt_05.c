void foo() {
    return;
}

void bar() {
    return foo(); // Error
}

int main() {
    return 0;
}

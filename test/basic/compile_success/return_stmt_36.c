struct Tmp {
    int x;
    int y;
};

int foo() {
    struct Tmp x = { .x = 0, .y = 1 };

    return x.x;
}

int main() {
    foo();

    return 0;
}

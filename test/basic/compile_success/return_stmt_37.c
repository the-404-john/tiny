struct Tmp {
    int x;
    int y;
};

struct Tmp foo() {
    struct Tmp x = { .x = 0, .y = 1 };

    return x;
}

int main() {
    foo();

    return 0;
}

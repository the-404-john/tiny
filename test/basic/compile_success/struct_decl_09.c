struct Tmp;

int foo() {
    struct Tmp {
        int x;
        int y;
    };

    return 0;
}

int main() {
    struct Tmp {
        int value;
        struct Tmp *next;
    };

    struct Tmp x = { .value = 0, .next = nullptr };

    return 0;
}

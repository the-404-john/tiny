int foo() {
    struct Tmp {
        int x;
        int y;
    };

    struct Tmp x = { .x = 0, .y = 1 };
    return x; // Error
}

int main() {
    return 0;
}

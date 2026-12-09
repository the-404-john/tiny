struct Tmp {
    int x;
    int y;
};

struct Tmp* foo() {
    return &( struct Tmp ){ .x = 0, .y = 1 };
}

int main() {
    struct Tmp *x = foo();

    return 0;
}

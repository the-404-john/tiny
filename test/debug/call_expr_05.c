struct Tmp {
    int x;
    int y;
};

struct Tmp foo() {
    return ( struct Tmp ){ .x = 1, .y = 2 };
}

int main() {
    struct Tmp x = foo();
    return 0;
}

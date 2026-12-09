struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp x = { .x = 0, .y = 1 };
    int *y = &x.x + 2;

    return 0;
}

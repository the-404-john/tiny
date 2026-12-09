struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp x = { .x = 0, .y = 1 };

    x.x;

    return 0;
}

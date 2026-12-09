struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp x = { .x = 0, .y = 1 };
    struct Tmp y = { .x = 0, .y = 1 };

    bool z = &x.x >= &y.x;

    return 0;
}

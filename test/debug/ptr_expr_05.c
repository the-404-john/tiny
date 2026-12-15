struct Tmp {
    int *y;
};

int main() {
    int x;
    struct Tmp y = { .y = &x };

    int *ptr = y.y;

    return 0;
}

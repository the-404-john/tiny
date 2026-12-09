struct Tmp {
    int x;
    int y;
};

int main() {
    typedef struct Tmp X;

    X x = { .x = 0, .y = 1 };

    return 0;
}

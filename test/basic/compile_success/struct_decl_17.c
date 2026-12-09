struct Tmp {
    unsigned x: 1;
    unsigned y: 3;
};

int main() {
    struct Tmp x = { .x = 0, .y = 7 };

    return 0;
}

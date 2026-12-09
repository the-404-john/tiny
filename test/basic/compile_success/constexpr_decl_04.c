struct Tmp {
    int x;
    int y;
};

int main() {
    constexpr struct Tmp x = { .x = 0, .y = 1 };

    return 0;
}

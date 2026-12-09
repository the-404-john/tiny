struct Tmp {
    int value;
    struct Tmp *next;
};

int main() {
    struct Tmp x = { .value = 0, .next = nullptr };

    return 0;
}

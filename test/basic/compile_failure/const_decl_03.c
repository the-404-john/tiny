struct Tmp {
    int x;
};

int main() {
    const struct Tmp x = { .x = 1 };

    x.x = 0; // Error

    return 0;
}

struct Tmp {
    const int x;
};

int main() {
    struct Tmp x = { .x = 1 };

    x.x = 0; // Error

    return 0;
}

struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp *x = nullptr;

    ( *x ).x = 0;

    return 0;
}

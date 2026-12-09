struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp *x;

    ( *x ).x = 0;

    return 0;
}

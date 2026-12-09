struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp *x;

    ( *x ).y = 0;

    return 0;
}

struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp *x = nullptr;

    int y = ( *x ).y;

    return 0;
}

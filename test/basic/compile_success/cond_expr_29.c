struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp *x = nullptr;

    true ? 1 : x->x;

    return 0;
}

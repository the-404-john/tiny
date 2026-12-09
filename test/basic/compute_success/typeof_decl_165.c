struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp *x = nullptr;

    typeof( x->x ) y;

    return 0;
}

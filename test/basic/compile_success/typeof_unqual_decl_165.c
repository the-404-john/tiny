struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp *x = nullptr;

    typeof_unqual( x->x ) y;

    return 0;
}

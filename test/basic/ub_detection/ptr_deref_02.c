struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp *x;

    *x = ( struct Tmp ){ .x = 0, .y = 1 };

    return 0;
}

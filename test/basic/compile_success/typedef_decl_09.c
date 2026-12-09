union Tmp {
    int x;
    float y;
};

int main() {
    typedef union Tmp X;

    X x = { .x = 0 };

    return 0;
}

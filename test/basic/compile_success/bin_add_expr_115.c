union Tmp {
    int x;
    float y;
};

int main() {
    int x = 0;
    union Tmp y = {};

    x + y.x;

    return 0;
}

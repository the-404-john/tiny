union Tmp {
    int x;
    float y;
};

int main() {
    int x = 0;
    union Tmp y = {};

    y.x - x;

    return 0;
}

union Tmp {
    int x;
    float y;
};

int main() {
    union Tmp y = {};

    y.x - -1;

    return 0;
}

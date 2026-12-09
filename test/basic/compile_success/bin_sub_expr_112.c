union Tmp {
    int x;
    float y;
};

int main() {
    union Tmp y = {};

    -1 - y.x;

    return 0;
}

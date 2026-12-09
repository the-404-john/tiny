union Tmp {
    int x;
    float y;
};

union Tmp foo( int x ) {
    union Tmp y = { 0 };

    return y;
}

int main() {
    return 0;
}

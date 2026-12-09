union Tmp {
    int x;
    float y;
};

int foo( union Tmp x[ static 1 ] ) {
    return 3;
}

int main() {
    return 0;
}

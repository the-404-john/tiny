union Tmp {
    int x;
    float y;
};

union Tmp foo() {
    union Tmp x = { .x = 0 };

    return x;
}

int main() {
    foo();

    return 0;
}

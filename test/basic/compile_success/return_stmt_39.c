union Tmp {
    int x;
    float y;
};

int foo() {
    union Tmp x = { .x = 0 };

    return x.x;
}

int main() {
    foo();

    return 0;
}

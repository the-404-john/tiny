union Tmp {
    int x;
    float y;
};

union Tmp foo() {
    return ( union Tmp ){ .x = 0 };
}

int main() {
    foo();

    return 0;
}

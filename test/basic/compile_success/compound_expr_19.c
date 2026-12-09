union Tmp {
    int x;
    float y;
};

int main() {
    union Tmp x = ( union Tmp ){ .x = 0 };

    return 0;
}

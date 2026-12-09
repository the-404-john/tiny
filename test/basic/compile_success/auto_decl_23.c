int main() {
    union Tmp {
        int x;
        float y;
    };

    auto x = ( union Tmp ){ .x = 0 };

    return 0;
}

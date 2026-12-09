union Tmp {
    int x;
    float y;
};

int main() {
    union Tmp x = ( union Tmp ){ .y = 0.0f };

    return 0;
}

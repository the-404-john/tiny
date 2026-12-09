union Tmp {
    int x;
    float y;
};

int main() {
    alignas( 16 ) union Tmp x;

    return 0;
}

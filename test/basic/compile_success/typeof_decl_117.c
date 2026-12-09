union Tmp {
    int x;
    float y;
};

int main() {
    union Tmp x;

    typeof( x ) y;

    return 0;
}

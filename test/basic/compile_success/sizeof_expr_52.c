union Tmp {
    int x;
    float y;
    union Tmp *z;
};

int main() {
    union Tmp x = {};

    sizeof( x );

    return 0;
}

union Tmp {
    int x;
    float y;
    union Tmp *z;
};

int main() {
    sizeof( union Tmp );

    return 0;
}

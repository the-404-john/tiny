union Tmp {
    int x;
    float y;
    int arr[ 1 ];
};

int main() {
    union Tmp x;
    union Tmp *y = &x;

    return 0;
}

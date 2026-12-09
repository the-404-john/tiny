union Tmp {
    int x;
    float y;
    int arr[ 1 ];
};

int main() {
    union Tmp x = { .arr = { 0 } };

    return 0;
}

union Tmp {
    int x;
    float y;
    int arr[ 1 ];
};

int main() {
    union Tmp x = { .x = 0 };

    return 0;
}

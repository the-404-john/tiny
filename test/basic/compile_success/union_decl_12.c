union Tmp {
    int x;

    struct {
        int length;
        int arr[];
    };
};

int main() {
    union Tmp x = { 0 };

    return 0;
}

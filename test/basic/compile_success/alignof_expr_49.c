struct Tmp {
    int x;
    int y;
    struct {
        int a;
        int b;
    };
};

int main() {
    alignof( struct Tmp );

    return 0;
}

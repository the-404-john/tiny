struct Tmp {
    int x;
    int y;
    struct {
        int a;
        int b;
    };
};

int main() {
    sizeof( struct Tmp );

    return 0;
}

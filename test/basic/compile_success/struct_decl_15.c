struct Tmp {
    int x;

    struct {
        int y;
        int z;
    };
};

int main() {
    struct Tmp x = {
        .x = 0,
        .y = 1,
        .z = 2
    };

    return 0;
}

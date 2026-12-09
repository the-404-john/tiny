union Tmp {
    int x;

    union {
        int y;
        float z;
    };
};

int main() {
    union Tmp x = { .y = 0 };

    return 0;
}

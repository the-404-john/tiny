struct Tmp {
    int x;
    int y;
};

struct Tmp foo( int x ) {
    struct Tmp y = { .x = 0, .y = 1 };

    return y;
}

int main() {
    return 0;
}

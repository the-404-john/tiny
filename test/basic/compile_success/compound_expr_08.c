struct Tmp {
    int x;
    int y;
};

struct Tmp foo() {
    return ( struct Tmp ){};
}

int main() {
    struct Tmp x = foo();

    return 0;
}

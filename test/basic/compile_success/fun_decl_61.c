enum Tmp {
    x,
    y,
    z
};

int foo( enum Tmp x[ static 1 ] ) {
    return 3;
}

int main() {
    return 0;
}

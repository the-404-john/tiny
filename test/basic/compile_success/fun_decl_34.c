struct Tmp {
    int x;
    int y;
};

int foo( struct Tmp x[ static 1 ] ) {
    return 3;
}

int main() {
    return 0;
}

union A {
    int x;
    float y;
};

union B {
    int z;
    union A a;
};

int main() {
    union B x = { .a = { 0 } };

    return 0;
}

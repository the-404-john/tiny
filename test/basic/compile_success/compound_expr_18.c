struct A {
    int x;
    int y;
};

struct B {
    struct A a;
};

int main() {
    struct B *arr = ( struct B[] ){
        { { 0, 0 } },
        { { 1, 1 } },
        { { 2, 2 } }
    };

    return 0;
}

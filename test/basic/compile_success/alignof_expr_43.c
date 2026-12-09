struct Tmp;

int foo() {
    struct Tmp {
        int x;
        int y;
    };

    alignof( struct Tmp );

    return 3;
}

int main() {
    struct Tmp {
        int val;
        struct Tmp *next;
    };

    alignof( struct Tmp );

    return 0;
}

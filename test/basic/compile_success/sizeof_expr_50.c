struct Tmp;

int foo() {
    struct Tmp {
        int x;
        float y;
    };

    struct Tmp x = {};

    sizeof( x );

    return 3;
}

int main() {
    struct Tmp {
        int x;
        int y;
    };

    struct Tmp x = {};

    sizeof( x );

    return 0;
}

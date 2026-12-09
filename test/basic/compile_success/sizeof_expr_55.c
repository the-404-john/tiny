union Tmp;

int foo() {
    union Tmp {
        int x;
        union Tmp *y;
    };

    sizeof( union Tmp );

    return 3;
}

int main() {
    union Tmp {
        int x;
        float y;
    };

    sizeof( union Tmp );

    return 0;
}

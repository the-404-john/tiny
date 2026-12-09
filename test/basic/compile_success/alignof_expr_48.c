union Tmp;

int foo() {
    union Tmp {
        int x;
        float y;
    };

    alignof( union Tmp );

    return 3;
}

int main() {
    union Tmp {
        int val;
        union Tmp *next;
    };

    alignof( union Tmp );

    return 0;
}

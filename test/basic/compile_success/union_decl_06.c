union Tmp;

int foo() {
    union Tmp {
        int x;
        float y;
    };

    return 0;
}

int main() {
    union Tmp {
        int x;
        union Tmp *y;
    };

    union Tmp x = { .y = nullptr };

    return 0;
}

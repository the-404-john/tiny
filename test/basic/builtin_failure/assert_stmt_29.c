int main() {
    union Tmp {
        int x;
        float y;
    };

    union Tmp x = {};

    assert( x ); // Error

    return 0;
}

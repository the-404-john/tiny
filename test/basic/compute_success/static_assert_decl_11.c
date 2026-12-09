union Tmp {
    int x;
    static_assert( sizeof( int ) == 4 );
    float y;
};

int main() {
    union Tmp x = { .x = 0 };

    return 0;
}

union Tmp {
    int x;
    float y;
    static_assert( sizeof( int ) == 4 );
};

int main() {
    union Tmp x = { .x = 0 };

    return 0;
}

union Tmp {
    static_assert( sizeof( int ) == 4 );
    int x;
    float y;
};

int main() {
    union Tmp x = { .x = 0 };

    return 0;
}

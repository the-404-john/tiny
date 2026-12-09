struct Tmp {
    int x;
    int y;
    static_assert( sizeof( int ) == 4 );
};

int main() {
    struct Tmp x = {};

    return 0;
}

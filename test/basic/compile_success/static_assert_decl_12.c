struct Tmp {
    int x;
    static_assert( sizeof( int ) == 4 );
    int y;
};

int main() {
    struct Tmp x = {};

    return 0;
}

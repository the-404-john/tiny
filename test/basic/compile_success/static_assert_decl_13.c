struct Tmp {
    static_assert( sizeof( int ) == 4 );
    int x;
    int y;
};

int main() {
    struct Tmp x = {};

    return 0;
}

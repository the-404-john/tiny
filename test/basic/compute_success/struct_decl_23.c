struct Tmp {
    int x;
    int y;
};

int main() {
    static struct Tmp x;

    assert( x.x == 0 );
    assert( x.y == 0 );

    return 0;
}

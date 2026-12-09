union Tmp {
    int x;
    float y;
};

int main() {
    static union Tmp x;

    assert( x.x == 0 );

    return 0;
}

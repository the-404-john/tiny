struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp {
        int val;
        struct Tmp *next;
    };

    struct Tmp x = { 0 };

    assert( x.val == 0 );
    assert( x.next == nullptr );

    return 0;
}

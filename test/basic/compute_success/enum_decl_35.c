enum Fst {
    X = 1
};

enum Snd {
    Y = ( enum Fst ) 2,
    Z
};

int main() {
    assert( Y == 2 );
    assert( Z == 3 );

    return 0;
}

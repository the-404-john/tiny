int main() {
    _BitInt( 2 ) x = 1wb,
                 y = x;

    assert( x == 1wb );
    assert( y == 1wb );

    return 0;
}

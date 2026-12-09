int main() {
    signed short x = 32'767;
    signed short y = -32'767 - 1;

    assert( x == 32'767 );
    assert( y == -32'767 - 1 );

    return 0;
}

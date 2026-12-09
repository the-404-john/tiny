int main() {
    signed int x = 2'147'483'647;
    signed int y = -2'147'483'647 - 1;

    assert( x == 2'147'483'647 );
    assert( y == -2'147'483'647 - 1 );

    return 0;
}

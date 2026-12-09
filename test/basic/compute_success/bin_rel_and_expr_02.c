int main() {
    bool x = false;
    bool y = true;

    assert( ( x && x ) == false );
    assert( ( x && y ) == false );
    assert( ( y && x ) == false );
    assert( ( y && y ) == true  );

    return 0;
}

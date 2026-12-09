int main() {
    bool x = false;
    bool y = true;

    assert( ( x || x ) == false );
    assert( ( x || y ) == true  );
    assert( ( y || x ) == true  );
    assert( ( y || y ) == true  );

    return 0;
}

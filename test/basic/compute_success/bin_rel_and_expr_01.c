int main() {
    assert( ( false && false ) == false );
    assert( ( false && true  ) == false );
    assert( ( true  && false ) == false );
    assert( ( true  && true  ) == true  );

    return 0;
}

int main() {
    assert( ( false || false ) == false );
    assert( ( false || true  ) == true  );
    assert( ( true  || false ) == true  );
    assert( ( true  || true  ) == true  );

    return 0;
}

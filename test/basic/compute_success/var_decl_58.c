int main() {
    unsigned long int x = 18'446'744'073'709'551'615lu;
    unsigned long int y = 0lu;

    assert( x == 18'446'744'073'709'551'615lu );
    assert( y == 0lu );

    return 0;
}

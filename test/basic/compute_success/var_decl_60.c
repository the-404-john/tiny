int main() {
    unsigned long long int x = 18'446'744'073'709'551'615llu;
    unsigned long long int y = 0llu;

    assert( x == 18'446'744'073'709'551'615llu );
    assert( y == 0llu );

    return 0;
}

int main() {
    sizeof( union Tmp { int x; float y; union Tmp *z; } );

    return 0;
}

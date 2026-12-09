int main() {
    sizeof( union { int x; float y; union Tmp *z; } );

    return 0;
}

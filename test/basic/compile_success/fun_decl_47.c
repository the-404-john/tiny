union Tmp {
    int x;
    float y;
};

int foo( const union Tmp *x ) {
    return 3;
}

int main() {
    return 0;
}

struct Tmp {
    int x;
    int y;
};

int foo( struct Tmp *x ) {
    return 3;
}

int main() {
    foo( &( struct Tmp ){ 0, 1 } );

    return 0;
}

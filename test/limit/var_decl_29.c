int foo( int * restrict x, int * restrict y ) { // Error
    return 3;
}

int main() {
    return 0;
}

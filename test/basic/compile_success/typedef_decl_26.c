typedef int X( int, int );

X foo;

int foo( int, int ) {
    return 3;
}

int main() {
    X *x = foo;

    return 0;
}

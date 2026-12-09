int foo( int x[ restrict ], int y[ restrict ] ) { // Error
    return 3;
}

int main() {
    return 0;
}

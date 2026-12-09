int foo() {
    return 3;
}

int main() {
    int *x = ( int[] ){ foo(), foo(), foo() };

    return 0;
}

int foo( int, int ) {
    return 3;
}

int main() {
    typeof_unqual( foo ) y;

    return 0;
}

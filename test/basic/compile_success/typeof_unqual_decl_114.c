struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp x;

    typeof_unqual( x ) y;

    return 0;
}

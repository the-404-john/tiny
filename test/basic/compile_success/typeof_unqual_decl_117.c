union Tmp {
    int x;
    float y;
};

int main() {
    union Tmp x;

    typeof_unqual( x ) y;

    return 0;
}

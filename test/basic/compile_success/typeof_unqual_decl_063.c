union Tmp {
    int x;
    float y;
};

int main() {
    typeof_unqual( union Tmp ) x;

    return 0;
}

struct Tmp {
    int x;
    int y;
};

int main() {
    typeof_unqual( const struct Tmp ) x; // Error

    return 0;
}

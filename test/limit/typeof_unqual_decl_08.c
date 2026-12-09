struct Tmp {
    int x;
    int y;
};

int main() {
    typeof_unqual( struct Tmp ) x; // Error

    return 0;
}

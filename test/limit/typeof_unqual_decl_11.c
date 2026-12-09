enum Tmp {
    X
};

int main() {
    typeof_unqual( const enum Tmp ) x; // Error

    return 0;
}

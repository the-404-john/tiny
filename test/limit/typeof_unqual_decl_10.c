enum Tmp {
    X
};

int main() {
    typeof_unqual( enum Tmp ) x; // Error

    return 0;
}

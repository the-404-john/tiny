typedef union {
    int x;
    float y;
} Tmp;

int main() {
    typeof_unqual( Tmp ) x;

    return 0;
}

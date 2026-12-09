typedef struct {
    int x;
    int y;
} Tmp;

int main() {
    typeof_unqual( Tmp ) x;

    return 0;
}

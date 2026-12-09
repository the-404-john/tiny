typedef union {
    int x;
    float y;
} Tmp;

int main() {
    alignof( Tmp );

    return 0;
}

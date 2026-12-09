struct Tmp {
    unsigned x;
    unsigned y: 1; // Error
};

int main() {
    return 0;
}

int main() {
    int x;

    *( true ? &x : nullptr ) = 0;

    return 0;
}

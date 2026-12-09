int main() {
    int *x;

    {
        int y;
        x = &y;
    }

    *x = 0;

    return 0;
}

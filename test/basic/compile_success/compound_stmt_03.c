int main() {
    int x = 0;

    {
        unsigned x = 1;

        {
            float x = 0.1;
        }
    }

    return 0;
}

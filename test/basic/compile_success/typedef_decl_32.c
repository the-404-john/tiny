typedef struct Tmp Tmp;

struct Tmp {
    int val;
    Tmp *next;
};

int main() {
    Tmp x = { .val = 0, .next = nullptr };

    return 0;
}

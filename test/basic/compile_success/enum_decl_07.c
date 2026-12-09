enum Tmp : int;

int main() {
    enum Tmp : int{
        X = 1,
        Y,
        Z
    };

    enum Tmp x = X;

    return 0;
}

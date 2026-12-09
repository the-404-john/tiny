int foo() {
out:
    return 3;
}

int main() {
    goto out;

out:
    return 0;
}

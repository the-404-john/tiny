void foo() {
    goto out;

    return;

out:
    ;
}

int main() {
    foo();

    return 0;
}

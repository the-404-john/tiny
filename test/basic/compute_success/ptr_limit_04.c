int *** *** *** *** foo() {
    return nullptr;
}

int main() {
    int *** *** *** ***ptr = foo();

    assert( ptr == nullptr );

    return 0;
}

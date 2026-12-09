int* foo() {
    return nullptr;
}

int main() {
    assert( foo() == nullptr );

    return 0;
}

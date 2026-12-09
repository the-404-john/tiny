int main() {
    unsigned char          x_01 = 0x80u;
    unsigned short         x_02 = 0x8000u;
    unsigned int           x_03 = 0x8000'0000u;
    unsigned long int      x_04 = 0x8000'0000'0000'0000lu;
    unsigned long long int x_05 = 0x8000'0000'0000'0000llu;

    assert( ( x_01 << 1 ) == 0x100u      );
    assert( ( x_02 << 1 ) == 0x1'0000u   );
    assert( ( x_03 << 1 ) == 0u          );
    assert( ( x_04 << 1 ) == 0lu         );
    assert( ( x_05 << 1 ) == 0llu        );

    return 0;
}

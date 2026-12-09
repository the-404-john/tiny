int main() {
    signed long long int x = 9'223'372'036'854'775'807ll;
    signed long long int y = -9'223'372'036'854'775'807ll - 1ll;

    assert( x == 9'223'372'036'854'775'807ll );
    assert( y == -9'223'372'036'854'775'807ll - 1l );

    return 0;
}

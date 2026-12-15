struct incomplete;

struct incomplete foo( struct incomplete *inc )
{
    return *inc;
}

int main()
{
    return 0;
}

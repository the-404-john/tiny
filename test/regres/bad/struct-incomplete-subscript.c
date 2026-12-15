struct incomplete;

void foo( struct incomplete *inc )
{
    inc[0];
}

int main()
{
    return 0;
}

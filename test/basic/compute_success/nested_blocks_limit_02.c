#include <assert.h>

struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp v = { 1, 1 }; // Level 1

    { int prev = v.x; struct Tmp v = { prev + 1,   2 }; // Level 2
    { int prev = v.x; struct Tmp v = { prev + 1,   3 }; // Level 3
    { int prev = v.x; struct Tmp v = { prev + 1,   4 }; // Level 4
    { int prev = v.x; struct Tmp v = { prev + 1,   5 }; // Level 5
    { int prev = v.x; struct Tmp v = { prev + 1,   6 }; // Level 6
    { int prev = v.x; struct Tmp v = { prev + 1,   7 }; // Level 7
    { int prev = v.x; struct Tmp v = { prev + 1,   8 }; // Level 8
    { int prev = v.x; struct Tmp v = { prev + 1,   9 }; // Level 9
    { int prev = v.x; struct Tmp v = { prev + 1,  10 }; // Level 10
    { int prev = v.x; struct Tmp v = { prev + 1,  11 }; // Level 11
    { int prev = v.x; struct Tmp v = { prev + 1,  12 }; // Level 12
    { int prev = v.x; struct Tmp v = { prev + 1,  13 }; // Level 13
    { int prev = v.x; struct Tmp v = { prev + 1,  14 }; // Level 14
    { int prev = v.x; struct Tmp v = { prev + 1,  15 }; // Level 15
    { int prev = v.x; struct Tmp v = { prev + 1,  16 }; // Level 16
    { int prev = v.x; struct Tmp v = { prev + 1,  17 }; // Level 17
    { int prev = v.x; struct Tmp v = { prev + 1,  18 }; // Level 18
    { int prev = v.x; struct Tmp v = { prev + 1,  19 }; // Level 19
    { int prev = v.x; struct Tmp v = { prev + 1,  20 }; // Level 20
    { int prev = v.x; struct Tmp v = { prev + 1,  21 }; // Level 21
    { int prev = v.x; struct Tmp v = { prev + 1,  22 }; // Level 22
    { int prev = v.x; struct Tmp v = { prev + 1,  23 }; // Level 23
    { int prev = v.x; struct Tmp v = { prev + 1,  24 }; // Level 24
    { int prev = v.x; struct Tmp v = { prev + 1,  25 }; // Level 25
    { int prev = v.x; struct Tmp v = { prev + 1,  26 }; // Level 26
    { int prev = v.x; struct Tmp v = { prev + 1,  27 }; // Level 27
    { int prev = v.x; struct Tmp v = { prev + 1,  28 }; // Level 28
    { int prev = v.x; struct Tmp v = { prev + 1,  29 }; // Level 29
    { int prev = v.x; struct Tmp v = { prev + 1,  30 }; // Level 30
    { int prev = v.x; struct Tmp v = { prev + 1,  31 }; // Level 31
    { int prev = v.x; struct Tmp v = { prev + 1,  32 }; // Level 32
    { int prev = v.x; struct Tmp v = { prev + 1,  33 }; // Level 33
    { int prev = v.x; struct Tmp v = { prev + 1,  34 }; // Level 34
    { int prev = v.x; struct Tmp v = { prev + 1,  35 }; // Level 35
    { int prev = v.x; struct Tmp v = { prev + 1,  36 }; // Level 36
    { int prev = v.x; struct Tmp v = { prev + 1,  37 }; // Level 37
    { int prev = v.x; struct Tmp v = { prev + 1,  38 }; // Level 38
    { int prev = v.x; struct Tmp v = { prev + 1,  39 }; // Level 39
    { int prev = v.x; struct Tmp v = { prev + 1,  40 }; // Level 40
    { int prev = v.x; struct Tmp v = { prev + 1,  41 }; // Level 41
    { int prev = v.x; struct Tmp v = { prev + 1,  42 }; // Level 42
    { int prev = v.x; struct Tmp v = { prev + 1,  43 }; // Level 43
    { int prev = v.x; struct Tmp v = { prev + 1,  44 }; // Level 44
    { int prev = v.x; struct Tmp v = { prev + 1,  45 }; // Level 45
    { int prev = v.x; struct Tmp v = { prev + 1,  46 }; // Level 46
    { int prev = v.x; struct Tmp v = { prev + 1,  47 }; // Level 47
    { int prev = v.x; struct Tmp v = { prev + 1,  48 }; // Level 48
    { int prev = v.x; struct Tmp v = { prev + 1,  49 }; // Level 49
    { int prev = v.x; struct Tmp v = { prev + 1,  50 }; // Level 50
    { int prev = v.x; struct Tmp v = { prev + 1,  51 }; // Level 51
    { int prev = v.x; struct Tmp v = { prev + 1,  52 }; // Level 52
    { int prev = v.x; struct Tmp v = { prev + 1,  53 }; // Level 53
    { int prev = v.x; struct Tmp v = { prev + 1,  54 }; // Level 54
    { int prev = v.x; struct Tmp v = { prev + 1,  55 }; // Level 55
    { int prev = v.x; struct Tmp v = { prev + 1,  56 }; // Level 56
    { int prev = v.x; struct Tmp v = { prev + 1,  57 }; // Level 57
    { int prev = v.x; struct Tmp v = { prev + 1,  58 }; // Level 58
    { int prev = v.x; struct Tmp v = { prev + 1,  59 }; // Level 59
    { int prev = v.x; struct Tmp v = { prev + 1,  60 }; // Level 60
    { int prev = v.x; struct Tmp v = { prev + 1,  61 }; // Level 61
    { int prev = v.x; struct Tmp v = { prev + 1,  62 }; // Level 62
    { int prev = v.x; struct Tmp v = { prev + 1,  63 }; // Level 63
    { int prev = v.x; struct Tmp v = { prev + 1,  64 }; // Level 64
    { int prev = v.x; struct Tmp v = { prev + 1,  65 }; // Level 65
    { int prev = v.x; struct Tmp v = { prev + 1,  66 }; // Level 66
    { int prev = v.x; struct Tmp v = { prev + 1,  67 }; // Level 67
    { int prev = v.x; struct Tmp v = { prev + 1,  68 }; // Level 68
    { int prev = v.x; struct Tmp v = { prev + 1,  69 }; // Level 69
    { int prev = v.x; struct Tmp v = { prev + 1,  70 }; // Level 70
    { int prev = v.x; struct Tmp v = { prev + 1,  71 }; // Level 71
    { int prev = v.x; struct Tmp v = { prev + 1,  72 }; // Level 72
    { int prev = v.x; struct Tmp v = { prev + 1,  73 }; // Level 73
    { int prev = v.x; struct Tmp v = { prev + 1,  74 }; // Level 74
    { int prev = v.x; struct Tmp v = { prev + 1,  75 }; // Level 75
    { int prev = v.x; struct Tmp v = { prev + 1,  76 }; // Level 76
    { int prev = v.x; struct Tmp v = { prev + 1,  77 }; // Level 77
    { int prev = v.x; struct Tmp v = { prev + 1,  78 }; // Level 78
    { int prev = v.x; struct Tmp v = { prev + 1,  79 }; // Level 79
    { int prev = v.x; struct Tmp v = { prev + 1,  80 }; // Level 80
    { int prev = v.x; struct Tmp v = { prev + 1,  81 }; // Level 81
    { int prev = v.x; struct Tmp v = { prev + 1,  82 }; // Level 82
    { int prev = v.x; struct Tmp v = { prev + 1,  83 }; // Level 83
    { int prev = v.x; struct Tmp v = { prev + 1,  84 }; // Level 84
    { int prev = v.x; struct Tmp v = { prev + 1,  85 }; // Level 85
    { int prev = v.x; struct Tmp v = { prev + 1,  86 }; // Level 86
    { int prev = v.x; struct Tmp v = { prev + 1,  87 }; // Level 87
    { int prev = v.x; struct Tmp v = { prev + 1,  88 }; // Level 88
    { int prev = v.x; struct Tmp v = { prev + 1,  89 }; // Level 89
    { int prev = v.x; struct Tmp v = { prev + 1,  90 }; // Level 90
    { int prev = v.x; struct Tmp v = { prev + 1,  91 }; // Level 91
    { int prev = v.x; struct Tmp v = { prev + 1,  92 }; // Level 92
    { int prev = v.x; struct Tmp v = { prev + 1,  93 }; // Level 93
    { int prev = v.x; struct Tmp v = { prev + 1,  94 }; // Level 94
    { int prev = v.x; struct Tmp v = { prev + 1,  95 }; // Level 95
    { int prev = v.x; struct Tmp v = { prev + 1,  96 }; // Level 96
    { int prev = v.x; struct Tmp v = { prev + 1,  97 }; // Level 97
    { int prev = v.x; struct Tmp v = { prev + 1,  98 }; // Level 98
    { int prev = v.x; struct Tmp v = { prev + 1,  99 }; // Level 99
    { int prev = v.x; struct Tmp v = { prev + 1, 100 }; // Level 100
    { int prev = v.x; struct Tmp v = { prev + 1, 101 }; // Level 101
    { int prev = v.x; struct Tmp v = { prev + 1, 102 }; // Level 102
    { int prev = v.x; struct Tmp v = { prev + 1, 103 }; // Level 103
    { int prev = v.x; struct Tmp v = { prev + 1, 104 }; // Level 104
    { int prev = v.x; struct Tmp v = { prev + 1, 105 }; // Level 105
    { int prev = v.x; struct Tmp v = { prev + 1, 106 }; // Level 106
    { int prev = v.x; struct Tmp v = { prev + 1, 107 }; // Level 107
    { int prev = v.x; struct Tmp v = { prev + 1, 108 }; // Level 108
    { int prev = v.x; struct Tmp v = { prev + 1, 109 }; // Level 109
    { int prev = v.x; struct Tmp v = { prev + 1, 110 }; // Level 110
    { int prev = v.x; struct Tmp v = { prev + 1, 111 }; // Level 111
    { int prev = v.x; struct Tmp v = { prev + 1, 112 }; // Level 112
    { int prev = v.x; struct Tmp v = { prev + 1, 113 }; // Level 113
    { int prev = v.x; struct Tmp v = { prev + 1, 114 }; // Level 114
    { int prev = v.x; struct Tmp v = { prev + 1, 115 }; // Level 115
    { int prev = v.x; struct Tmp v = { prev + 1, 116 }; // Level 116
    { int prev = v.x; struct Tmp v = { prev + 1, 117 }; // Level 117
    { int prev = v.x; struct Tmp v = { prev + 1, 118 }; // Level 118
    { int prev = v.x; struct Tmp v = { prev + 1, 119 }; // Level 119
    { int prev = v.x; struct Tmp v = { prev + 1, 120 }; // Level 120
    { int prev = v.x; struct Tmp v = { prev + 1, 121 }; // Level 121
    { int prev = v.x; struct Tmp v = { prev + 1, 122 }; // Level 122
    { int prev = v.x; struct Tmp v = { prev + 1, 123 }; // Level 123
    { int prev = v.x; struct Tmp v = { prev + 1, 124 }; // Level 124
    { int prev = v.x; struct Tmp v = { prev + 1, 125 }; // Level 125
    { int prev = v.x; struct Tmp v = { prev + 1, 126 }; // Level 126
    { int prev = v.x; struct Tmp v = { prev + 1, 127 }; // Level 127

    assert( v.x == 127 && v.y == 127 ); }
    assert( v.x == 126 && v.y == 126 ); }
    assert( v.x == 125 && v.y == 125 ); }
    assert( v.x == 124 && v.y == 124 ); }
    assert( v.x == 123 && v.y == 123 ); }
    assert( v.x == 122 && v.y == 122 ); }
    assert( v.x == 121 && v.y == 121 ); }
    assert( v.x == 120 && v.y == 120 ); }
    assert( v.x == 119 && v.y == 119 ); }
    assert( v.x == 118 && v.y == 118 ); }
    assert( v.x == 117 && v.y == 117 ); }
    assert( v.x == 116 && v.y == 116 ); }
    assert( v.x == 115 && v.y == 115 ); }
    assert( v.x == 114 && v.y == 114 ); }
    assert( v.x == 113 && v.y == 113 ); }
    assert( v.x == 112 && v.y == 112 ); }
    assert( v.x == 111 && v.y == 111 ); }
    assert( v.x == 110 && v.y == 110 ); }
    assert( v.x == 109 && v.y == 109 ); }
    assert( v.x == 108 && v.y == 108 ); }
    assert( v.x == 107 && v.y == 107 ); }
    assert( v.x == 106 && v.y == 106 ); }
    assert( v.x == 105 && v.y == 105 ); }
    assert( v.x == 104 && v.y == 104 ); }
    assert( v.x == 103 && v.y == 103 ); }
    assert( v.x == 102 && v.y == 102 ); }
    assert( v.x == 101 && v.y == 101 ); }
    assert( v.x == 100 && v.y == 100 ); }
    assert( v.x ==  99 && v.y ==  99 ); }
    assert( v.x ==  98 && v.y ==  98 ); }
    assert( v.x ==  97 && v.y ==  97 ); }
    assert( v.x ==  96 && v.y ==  96 ); }
    assert( v.x ==  95 && v.y ==  95 ); }
    assert( v.x ==  94 && v.y ==  94 ); }
    assert( v.x ==  93 && v.y ==  93 ); }
    assert( v.x ==  92 && v.y ==  92 ); }
    assert( v.x ==  91 && v.y ==  91 ); }
    assert( v.x ==  90 && v.y ==  90 ); }
    assert( v.x ==  89 && v.y ==  89 ); }
    assert( v.x ==  88 && v.y ==  88 ); }
    assert( v.x ==  87 && v.y ==  87 ); }
    assert( v.x ==  86 && v.y ==  86 ); }
    assert( v.x ==  85 && v.y ==  85 ); }
    assert( v.x ==  84 && v.y ==  84 ); }
    assert( v.x ==  83 && v.y ==  83 ); }
    assert( v.x ==  82 && v.y ==  82 ); }
    assert( v.x ==  81 && v.y ==  81 ); }
    assert( v.x ==  80 && v.y ==  80 ); }
    assert( v.x ==  79 && v.y ==  79 ); }
    assert( v.x ==  78 && v.y ==  78 ); }
    assert( v.x ==  77 && v.y ==  77 ); }
    assert( v.x ==  76 && v.y ==  76 ); }
    assert( v.x ==  75 && v.y ==  75 ); }
    assert( v.x ==  74 && v.y ==  74 ); }
    assert( v.x ==  73 && v.y ==  73 ); }
    assert( v.x ==  72 && v.y ==  72 ); }
    assert( v.x ==  71 && v.y ==  71 ); }
    assert( v.x ==  70 && v.y ==  70 ); }
    assert( v.x ==  69 && v.y ==  69 ); }
    assert( v.x ==  68 && v.y ==  68 ); }
    assert( v.x ==  67 && v.y ==  67 ); }
    assert( v.x ==  66 && v.y ==  66 ); }
    assert( v.x ==  65 && v.y ==  65 ); }
    assert( v.x ==  64 && v.y ==  64 ); }
    assert( v.x ==  63 && v.y ==  63 ); }
    assert( v.x ==  62 && v.y ==  62 ); }
    assert( v.x ==  61 && v.y ==  61 ); }
    assert( v.x ==  60 && v.y ==  60 ); }
    assert( v.x ==  59 && v.y ==  59 ); }
    assert( v.x ==  58 && v.y ==  58 ); }
    assert( v.x ==  57 && v.y ==  57 ); }
    assert( v.x ==  56 && v.y ==  56 ); }
    assert( v.x ==  55 && v.y ==  55 ); }
    assert( v.x ==  54 && v.y ==  54 ); }
    assert( v.x ==  53 && v.y ==  53 ); }
    assert( v.x ==  52 && v.y ==  52 ); }
    assert( v.x ==  51 && v.y ==  51 ); }
    assert( v.x ==  50 && v.y ==  50 ); }
    assert( v.x ==  49 && v.y ==  49 ); }
    assert( v.x ==  48 && v.y ==  48 ); }
    assert( v.x ==  47 && v.y ==  47 ); }
    assert( v.x ==  46 && v.y ==  46 ); }
    assert( v.x ==  45 && v.y ==  45 ); }
    assert( v.x ==  44 && v.y ==  44 ); }
    assert( v.x ==  43 && v.y ==  43 ); }
    assert( v.x ==  42 && v.y ==  42 ); }
    assert( v.x ==  41 && v.y ==  41 ); }
    assert( v.x ==  40 && v.y ==  40 ); }
    assert( v.x ==  39 && v.y ==  39 ); }
    assert( v.x ==  38 && v.y ==  38 ); }
    assert( v.x ==  37 && v.y ==  37 ); }
    assert( v.x ==  36 && v.y ==  36 ); }
    assert( v.x ==  35 && v.y ==  35 ); }
    assert( v.x ==  34 && v.y ==  34 ); }
    assert( v.x ==  33 && v.y ==  33 ); }
    assert( v.x ==  32 && v.y ==  32 ); }
    assert( v.x ==  31 && v.y ==  31 ); }
    assert( v.x ==  30 && v.y ==  30 ); }
    assert( v.x ==  29 && v.y ==  29 ); }
    assert( v.x ==  28 && v.y ==  28 ); }
    assert( v.x ==  27 && v.y ==  27 ); }
    assert( v.x ==  26 && v.y ==  26 ); }
    assert( v.x ==  25 && v.y ==  25 ); }
    assert( v.x ==  24 && v.y ==  24 ); }
    assert( v.x ==  23 && v.y ==  23 ); }
    assert( v.x ==  22 && v.y ==  22 ); }
    assert( v.x ==  21 && v.y ==  21 ); }
    assert( v.x ==  20 && v.y ==  20 ); }
    assert( v.x ==  19 && v.y ==  19 ); }
    assert( v.x ==  18 && v.y ==  18 ); }
    assert( v.x ==  17 && v.y ==  17 ); }
    assert( v.x ==  16 && v.y ==  16 ); }
    assert( v.x ==  15 && v.y ==  15 ); }
    assert( v.x ==  14 && v.y ==  14 ); }
    assert( v.x ==  13 && v.y ==  13 ); }
    assert( v.x ==  12 && v.y ==  12 ); }
    assert( v.x ==  11 && v.y ==  11 ); }
    assert( v.x ==  10 && v.y ==  10 ); }
    assert( v.x ==   9 && v.y ==   9 ); }
    assert( v.x ==   8 && v.y ==   8 ); }
    assert( v.x ==   7 && v.y ==   7 ); }
    assert( v.x ==   6 && v.y ==   6 ); }
    assert( v.x ==   5 && v.y ==   5 ); }
    assert( v.x ==   4 && v.y ==   4 ); }
    assert( v.x ==   3 && v.y ==   3 ); }
    assert( v.x ==   2 && v.y ==   2 ); }

    assert( v.x ==   1 && v.y ==   1 );

    return 0;
}

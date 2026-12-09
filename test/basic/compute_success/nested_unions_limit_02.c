union Tmp_001 {
union Tmp_002 {
union Tmp_003 {
union Tmp_004 {
union Tmp_005 {
union Tmp_006 {
union Tmp_007 {
union Tmp_008 {
union Tmp_009 {
union Tmp_010 {
union Tmp_011 {
union Tmp_012 {
union Tmp_013 {
union Tmp_014 {
union Tmp_015 {
union Tmp_016 {
union Tmp_017 {
union Tmp_018 {
union Tmp_019 {
union Tmp_020 {
union Tmp_021 {
union Tmp_022 {
union Tmp_023 {
union Tmp_024 {
union Tmp_025 {
union Tmp_026 {
union Tmp_027 {
union Tmp_028 {
union Tmp_029 {
union Tmp_030 {
union Tmp_031 {
union Tmp_032 {
union Tmp_033 {
union Tmp_034 {
union Tmp_035 {
union Tmp_036 {
union Tmp_037 {
union Tmp_038 {
union Tmp_039 {
union Tmp_040 {
union Tmp_041 {
union Tmp_042 {
union Tmp_043 {
union Tmp_044 {
union Tmp_045 {
union Tmp_046 {
union Tmp_047 {
union Tmp_048 {
union Tmp_049 {
union Tmp_050 {
union Tmp_051 {
union Tmp_052 {
union Tmp_053 {
union Tmp_054 {
union Tmp_055 {
union Tmp_056 {
union Tmp_057 {
union Tmp_058 {
union Tmp_059 {
union Tmp_060 {
union Tmp_061 {
union Tmp_062 {
union Tmp_063 {
    int x;
} x_063;
} x_062;
} x_061;
} x_060;
} x_059;
} x_058;
} x_057;
} x_056;
} x_055;
} x_054;
} x_053;
} x_052;
} x_051;
} x_050;
} x_049;
} x_048;
} x_047;
} x_046;
} x_045;
} x_044;
} x_043;
} x_042;
} x_041;
} x_040;
} x_039;
} x_038;
} x_037;
} x_036;
} x_035;
} x_034;
} x_033;
} x_032;
} x_031;
} x_030;
} x_029;
} x_028;
} x_027;
} x_026;
} x_025;
} x_024;
} x_023;
} x_022;
} x_021;
} x_020;
} x_019;
} x_018;
} x_017;
} x_016;
} x_015;
} x_014;
} x_013;
} x_012;
} x_011;
} x_010;
} x_009;
} x_008;
} x_007;
} x_006;
} x_005;
} x_004;
} x_003;
} x_002;
};

int main() {
    union Tmp_001 x_001 = {
              .x_002.x_003.x_004.x_005.x_006.x_007.x_008.x_009.x_010
        .x_011.x_012.x_013.x_014.x_015.x_016.x_017.x_018.x_019.x_020
        .x_021.x_022.x_023.x_024.x_025.x_026.x_027.x_028.x_029.x_030
        .x_031.x_032.x_033.x_034.x_035.x_036.x_037.x_038.x_039.x_040
        .x_041.x_042.x_043.x_044.x_045.x_046.x_047.x_048.x_049.x_050
        .x_051.x_052.x_053.x_054.x_055.x_056.x_057.x_058.x_059.x_060
        .x_061.x_062.x_063.x = 1
    };

    assert(
        1 ==  x_001.x_002.x_003.x_004.x_005.x_006.x_007.x_008.x_009.x_010
             .x_011.x_012.x_013.x_014.x_015.x_016.x_017.x_018.x_019.x_020
             .x_021.x_022.x_023.x_024.x_025.x_026.x_027.x_028.x_029.x_030
             .x_031.x_032.x_033.x_034.x_035.x_036.x_037.x_038.x_039.x_040
             .x_041.x_042.x_043.x_044.x_045.x_046.x_047.x_048.x_049.x_050
             .x_051.x_052.x_053.x_054.x_055.x_056.x_057.x_058.x_059.x_060
             .x_061.x_062.x_063.x
    );

    return 0;
}

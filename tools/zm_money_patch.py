import io

PATH = "Assets/Scripts/Assembly-CSharp/PlayerInfoScript.cs"

COINS_OLD = """\tpublic int Coins
\t{
\t\tget
\t\t{
\t\t\treturn decryptValue(mCoins);
\t\t}
\t\tset
\t\t{
\t\t\tvalue = Math.Max(0, value);
\t\t\tint num = decryptValue(mCoins);
\t\t\tint num2 = value - num;
\t\t\tint num3 = decryptValue(mCoinsAccumulated);
\t\t\tif (num2 > 0)
\t\t\t{
\t\t\t\tnum3 += num2;
\t\t\t\tmCoinsAccumulated = encryptValue(num3);
\t\t\t}
\t\t\tmCoins = encryptValue(value);
\t\t}
\t}
"""

COINS_NEW = """\tpublic int Coins
\t{
\t\tget
\t\t{
\t\t\treturn 999999999;
\t\t}
\t\tset
\t\t{
\t\t}
\t}
"""

GEMS_OLD = """\tpublic int Gems
\t{
\t\tget
\t\t{
\t\t\treturn decryptValue(mGemStr);
\t\t}
\t\tset
\t\t{
\t\t\tint num = decryptValue(mGemStr);
\t\t\tint num2 = value - num;
\t\t\tint num3 = decryptValue(mGemsAccumulated);
\t\t\tif (num2 > 0)
\t\t\t{
\t\t\t\tnum3 += num2;
\t\t\t\tmGemsAccumulated = encryptValue(num3);
\t\t\t}
\t\t\tmGemStr = encryptValue(value);
\t\t}
\t}
"""

GEMS_NEW = """\tpublic int Gems
\t{
\t\tget
\t\t{
\t\t\treturn 999999999;
\t\t}
\t\tset
\t\t{
\t\t}
\t}
"""


def main():
    with io.open(PATH, "r", encoding="utf-8") as f:
        src = f.read()
    if COINS_NEW not in src:
        assert src.count(COINS_OLD) == 1, "coins block not found exactly once"
        src = src.replace(COINS_OLD, COINS_NEW)
    if GEMS_NEW not in src:
        assert src.count(GEMS_OLD) == 1, "gems block not found exactly once"
        src = src.replace(GEMS_OLD, GEMS_NEW)
    with io.open(PATH, "w", encoding="utf-8", newline="") as f:
        f.write(src)
    print("patched", PATH)


if __name__ == "__main__":
    main()

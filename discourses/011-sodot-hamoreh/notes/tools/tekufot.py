"""The sixteen seasons of four years, by his figures: the first Nisan is אלד"א, night of the fourth day, first hour
(אוצר עדן גנוז 13.41), and between season and season ninety-one days and seven hours and a half. Prints the table and
checks his signs: אלד"א בלה"ו גיו"א דיז"ו; אזג"י ואט"ד; the nights and days of each season (סתרי תורה 13.7-13.8)."""
HEB = " אבגדהוז"
def season(k):
    t = 3 * 24 + k * (91 * 24 + 7.5)                      # hours from the night that opens the first day
    d, h = int(t // 24) % 7, t % 24
    return ("ל" if h < 12 else "י"), d + 1, h % 12        # night or day, day of the week, hours gone in it
rows = [[season(4 * y + s) for s in range(4)] for y in range(4)]
signs = " ".join("אבגד"[y] + rows[y][0][0] + HEB[rows[y][0][1]] + ("א" if rows[y][0][2] == 0 else "ו") for y in range(4))
assert signs == "אלדא בלהו גיוא דיזו", signs
assert ["".join(rows[y][s][0] for y in range(4)) for s in range(4)] == ["לליי", "לייל", "יילל", "יללי"]
assert [int(rows[0][s][2]) for s in range(4)] == [0, 7, 3, 10] and [rows[1][s][2] for s in range(4)] == [6, 1.5, 9, 4.5]
name = {0: "א", 6: "סוף ו", 7.5: "ז ומחצה", 1.5: "א ומחצה", 3: "ג", 9: "ט", 10.5: "י ומחצה", 4.5: "ד ומחצה"}
if __name__ == "__main__":
    print("| השנה | ניסן | תמוז | תשרי | טבת |\n|---|---|---|---|---|")
    for y in range(4):
        print("| " + "אבגד"[y] + " | " + " | ".join(("ליל " if a == "ל" else "יום ") + HEB[d] + ", " + name[h] for a, d, h in rows[y]) + " |")
    print(signs, "| the next four years:", [HEB[season(16 + 4 * y)[1]] for y in range(4)])

import io

p = r"C:\Users\zohei\AppData\Local\Temp\boucle-loop-energysystemmodels.xml"
t = io.open(p, encoding="utf-16").read()
lignes = t.splitlines()
for i in range(10, 16):
    print(i + 1, repr(lignes[i]))
print("nb lignes :", len(lignes))
print("occurrences <CalendarTrigger> :", t.count("<CalendarTrigger>"))
print("occurrences </CalendarTrigger> :", t.count("</CalendarTrigger>"))
print("occurrences </DaysOfWeek> :", t.count("</DaysOfWeek>"))
print("occurrences <DaysOfWeek> :", t.count("<DaysOfWeek>"))
